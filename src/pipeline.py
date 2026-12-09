"""摘要检索与结构化问答流水线，模型和索引供批量问答复用。"""

from __future__ import annotations

import json
from copy import deepcopy
import os
import socket
import time
import urllib.error
import urllib.request
from http.client import IncompleteRead
from pathlib import Path

from src.evaluation.citation_check import check_citations
from src.evaluation.answer_validation import check_answer_evidence, check_claim_bindings, validation_status
from src.retrieval.bm25 import BM25Index
from src.retrieval.chunking_experiment import chunk_article
from src.retrieval.embeddings import load_embedding_model
from src.retrieval.hybrid import fuse_scores, top_k, merge_query_rankings
from src.retrieval.query_expansion import retrieval_queries
from src.schema import coerce_answer, parse_structured, validate_evidence

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ARTICLES = ROOT / "data/raw/pubmed_articles.json"
DEFAULT_MODEL = "BAAI/bge-small-en-v1.5"
DEFAULT_CHUNKING_STRATEGY = "sentence"
DEFAULT_CHUNK_LIMIT = 512
DEFAULT_CHUNK_OVERLAP = 64
DEEPSEEK_URL = "https://api.deepseek.com/chat/completions"


class RetrievalError(RuntimeError):
    """The question could not be searched in the selected corpus."""


class APIConfigurationError(RuntimeError):
    pass


class APIResponseError(ValueError):
    pass


def load_articles(path: Path | str = DEFAULT_ARTICLES) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def build_text(article: dict) -> str:
    """整篇标题+摘要供 BM25 和历史不分块对照使用。"""
    return article["title"] + " " + article["abstract"]


def load_api_key(env_path: Path | str | None = None, key: str = "DEEPSEEK_API_KEY") -> str:
    """优先读环境变量，其次读项目根目录 .env。"""
    if value := os.environ.get(key, "").strip():
        return value
    path = Path(env_path) if env_path else ROOT / ".env"
    if path.exists():
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith(f"{key}="):
                    value = line.split("=", 1)[1].strip()
                    if value:
                        return value
    raise APIConfigurationError(f"找不到 API key：请设置环境变量 {key} 或在 {path} 中配置")


def call_llm(prompt: str, api_key: str, model: str = "deepseek-chat", max_tokens: int = 1000,
             return_metadata: bool = False, temperature: float = 0.0) -> str | dict:
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": temperature,
    }
    req = urllib.request.Request(
        DEEPSEEK_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = resp.read()
    try:
        data = json.loads(body)
        choice = data["choices"][0]
        content = choice["message"]["content"]
        if not isinstance(content, str):
            raise TypeError("Expected text from the model")
    except (ValueError, TypeError, KeyError, IndexError) as exc:
        raise APIResponseError("Invalid completion response") from exc
    result = {"raw_output": content, "finish_reason": choice.get("finish_reason"),
              "usage": data.get("usage", {})}
    return result if return_metadata else result["raw_output"]


def build_structured_prompt(question: str, retrieved: list[dict]) -> str:
    literature = [
        f"[PMID: {a['pmid']}] {a['title']}\n{a['abstract']}"
        for a in retrieved
    ]
    context = "\n\n".join(literature)
    return f"""请根据以下文献资料回答用户的问题。只输出一个 JSON 对象，不要输出任何其它文字、注释或 Markdown 代码围栏。

【文献资料】
{context}

【用户问题】
{question}

【输出 JSON 结构】
{{
  "question": "用户问题原文",
  "question_type": "efficacy|pharmacokinetics|safety|clinical_use|mechanism|overdose_management|pregnancy_child|other",
  "answer": "可读回答，每个结论句末标注 (PMID: xxxxx)",
  "answer_status": "answered|partially_answered|insufficient_evidence",
  "compound": "主要研究药物/化合物；不明确或不适用时填空字符串，不得默认猜测药物",
  "target": "靶点/机制，没有则 null",
  "evidence": [
    {{
      "pmid": "必须来自上方资料",
      "study_type": "RCT|meta-analysis|systematic_review|narrative_review|cohort|case-control|cross-sectional|animal_in_vivo|in_vitro|case_report|protocol|other|not_reported",
      "species_or_population": "人群/物种，如 human adults、mice、HepG2 cells，未知填 not_reported",
      "intervention": "干预/暴露，未知 null",
      "dose": "剂量数值，未知 null",
      "dose_unit": "剂量单位，未知 null",
      "route": "给药途径，未知 null",
      "duration": "用药时长，未知 null",
      "endpoint": "研究终点，如 ALT、Cmax、疼痛评分",
      "result_direction": "increase|decrease|no_difference|mixed|not_reported",
      "answer_quotes": ["从 answer 逐字复制的完整断言，保留限定条件及该条 PMID 引用"],
      "evidence_role": "supports|contradicts|background",
      "evidence_sentence": "与 answer_quotes 对应的摘要逐字片段，可包含连续多句，不得改写或省略片段内部文字",
      "limitations": "该文献自身局限，未知 null"
    }}
  ],
  "contradictory_evidence": [],
  "confidence": "high|medium|low",
  "limitations": "本回答的整体局限",
  "disclaimer": "For literature research only; not a substitute for professional medical, pharmaceutical or toxicological judgement."
}}

【回答要求】
- answer、limitations 和 disclaimer 用英文，摘录沿用摘要原文。回答约 150 词以内，最多 8 条 evidence。只引用本次资料。每个实质性断言保留研究对象、比较组、结局与适用条件，并附 PMID。
- 问题要求的对象或结局缺乏证据时，用 insufficient_evidence 说明缺什么。引用背景资料时，说明它实际研究了什么。判断“本次资料未报告”前核对所有输入摘要，将这项判断与具体背景事实分句表达。
- 数值和单位照录。疑似排版错误应指出待核之处。NNT、NNH、相对风险等效应量须分别写明各自的对照组。
- 只有干预或暴露与结局的方向性比较才填写 result_direction。机制描述、描述性比例、未报告方向或“缺乏影响的证据”均填 not_reported。

【证据绑定】
- answer_quotes 从正文逐字复制能唯一定位的完整断言，包含限定条件及对应 PMID。每一处引用都要绑定，同一篇文献支持多处回答时分别列出。
- evidence_sentence 从该 PMID 摘要中复制最短且充分的连续原文，可保留连续多句。事实散落在不同位置或来源时，用多条 evidence 绑定同一断言，保留原文和比较条件。
- supports 表示直接支持，contradicts 表示反向证据，background 用于背景。回答应写明证据分歧。拒答中的背景引用也要绑定，完全没有可用证据时 evidence 可为空。不要生成 result 字段。
"""


def _api_error_type(exc: Exception) -> str:
    if isinstance(exc, urllib.error.HTTPError):
        if exc.code == 429:
            return "api_rate_limit"
        if exc.code in {401, 403}:
            return "api_auth"
        if exc.code == 408:
            return "api_timeout"
        if exc.code in {500, 502, 503, 504}:
            return "api_unavailable"
        return "api_error"
    if isinstance(exc, urllib.error.URLError):
        exc = exc.reason
    if isinstance(exc, TimeoutError):
        return "api_timeout"
    if isinstance(exc, socket.gaierror) and exc.errno == socket.EAI_AGAIN:
        return "api_unavailable"
    if isinstance(exc, (ConnectionError, IncompleteRead)):
        return "api_unavailable"
    return "api_error"


def _generate_answer(prompt: str, api_key: str | None) -> tuple[dict | None, list[dict]]:
    attempts = []
    if not api_key:
        try:
            api_key = load_api_key()
        except (APIConfigurationError, OSError):
            return None, []

    for attempt in range(2):
        try:
            response = call_llm(prompt, api_key, max_tokens=3000, return_metadata=True)
        except (urllib.error.URLError, TimeoutError, ConnectionError, IncompleteRead, APIResponseError) as exc:
            error_type = _api_error_type(exc)
            attempts.append({"prompt": prompt, "error_type": error_type})
            if attempt or error_type not in {"api_rate_limit", "api_timeout", "api_unavailable"}:
                break
            delay = 1
            if isinstance(exc, urllib.error.HTTPError) and exc.headers:
                retry_after = exc.headers.get("Retry-After")
                if retry_after is not None:
                    try:
                        delay = int(retry_after)
                    except ValueError:
                        break
                    if not 0 <= delay <= 5:
                        break
            time.sleep(delay)
            continue

        record = {**response, "prompt": prompt, "error_type": None, "parse_error": None}
        attempts.append(record)
        try:
            if response["finish_reason"] == "length":
                raise ValueError("Output truncated: finish_reason=length")
            answer = coerce_answer(parse_structured(response["raw_output"]))
        except ValueError as exc:
            if response["finish_reason"] == "length":
                error_type, hint = "truncated_output", "请缩短回答，最多使用 3 条证据。"
            elif isinstance(exc, json.JSONDecodeError):
                error_type, hint = "invalid_json", "请只返回一个完整的 JSON 对象。"
            else:
                error_type, hint = "schema_validation_error", "请检查必填字段、数据类型和 answer_status。"
            record.update(error_type=error_type, parse_error=str(exc))
            prompt += "\n" + hint
        else:
            return answer, attempts
    return None, attempts


class LiteratureQAPipeline:
    def __init__(
        self,
        articles_path: Path | str = DEFAULT_ARTICLES,
        model_name: str = DEFAULT_MODEL,
        k: int = 5,
        api_key: str | None = None,
        local_files_only: bool = True,
        retrieval_mode: str = "hybrid",
        alpha: float = 0.6,
        alias_expansion: bool = False,
        chunking_strategy: str = DEFAULT_CHUNKING_STRATEGY,
        chunk_limit: int = DEFAULT_CHUNK_LIMIT,
        chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
        articles: list[dict] | None = None,
        embedding_model=None,
    ):
        if retrieval_mode not in {"dense", "bm25", "hybrid"}:
            raise ValueError(f"未知 retrieval_mode={retrieval_mode!r}")
        if not 0.0 <= alpha <= 1.0:
            raise ValueError("alpha 必须在 [0,1] 之间")
        if chunking_strategy not in {"sentence", "none"}:
            raise ValueError("chunking_strategy 必须为 sentence 或 none")
        if not 0 <= chunk_overlap < chunk_limit:
            raise ValueError("Require 0 <= chunk_overlap < chunk_limit")
        if isinstance(k, bool) or not isinstance(k, int) or k < 1:
            raise ValueError("k must be a positive integer")

        self.articles = deepcopy(articles) if articles is not None else load_articles(articles_path)
        if not self.articles or len({str(a["pmid"]) for a in self.articles}) != len(self.articles):
            raise ValueError("Corpus must contain articles with unique PMIDs")
        self.corpus_pmids = [a["pmid"] for a in self.articles]
        self.abstract_map = {
            str(a["pmid"]): a.get("abstract", "") for a in self.articles
        }
        self.k = k
        self.retrieval_mode = retrieval_mode
        self.alpha = alpha
        self.alias_expansion = alias_expansion
        self.chunking_strategy = "none" if retrieval_mode == "bm25" else chunking_strategy

        texts = [build_text(a) for a in self.articles]
        self.model = None
        self.index = None
        model_limit = None
        self.chunks, self.chunk_article_indices = [], []
        self.article_chunk_counts = [0] * len(self.articles)
        if retrieval_mode != "bm25":
            import faiss

            self.model = (embedding_model if embedding_model is not None else
                          load_embedding_model(model_name, local_files_only=local_files_only))
            model_limit = self.model.max_seq_length
            if chunking_strategy != "none" and chunk_limit > model_limit:
                raise ValueError("chunk_limit exceeds the embedding model input limit")
            for article_index, article in enumerate(self.articles):
                if chunking_strategy == "none":
                    group = [{"pmid": str(article["pmid"]), "chunk_id": f"{article['pmid']}:0",
                              "text": texts[article_index]}]
                else:
                    group = chunk_article(article, self.model.tokenizer, strategy="sentence",
                                          model_limit=model_limit, chunk_limit=chunk_limit, overlap=chunk_overlap)
                self.chunks.extend(group)
                self.chunk_article_indices.extend([article_index] * len(group))
                self.article_chunk_counts[article_index] = len(group)
            vectors = self.model.encode([c["text"] for c in self.chunks],
                                        batch_size=16, show_progress_bar=False)
            self.index = faiss.IndexFlatL2(vectors.shape[1])
            self.index.add(vectors)
        self.retrieval_config = {
            "chunking_strategy": self.chunking_strategy,
            "chunk_limit": chunk_limit if self.model is not None else None,
            "chunk_overlap": chunk_overlap if self.model is not None else None,
            "model_limit": model_limit,
            "document_count": len(self.articles), "chunk_count": len(self.chunks),
            "split_document_count": sum(n > 1 for n in self.article_chunk_counts),
            "dense_aggregation": "max_per_document" if self.model is not None else None,
            "bm25_input": "full_article" if retrieval_mode != "dense" else None,
            "generation_context": "full_abstract", "retrieval_mode": retrieval_mode,
            "alpha": alpha, "k": k, "alias_expansion": alias_expansion,
        }

        self.bm25 = None
        if retrieval_mode in {"bm25", "hybrid"}:
            self.bm25 = BM25Index(texts)

        self.api_key = api_key

    def retrieve(self, question: str, k: int | None = None, expand: bool = True) -> list[dict]:
        """按 retrieval_mode 检索 top-k。

        - dense：BGE 块向量 + FAISS，同篇取最小距离（最高相似度）
        - bm25：关键词检索
        - hybrid：两路分数 min-max 归一化后按 alpha 加权融合（默认 dense 0.6）

        expand=True 时保留既有机制扩展；alias_expansion=True 时还分别检索两种药名，
        按最佳名次、名次总和、PMID 合并去重，最终仍只返回 k 篇。给模型看的
        原题与引用/证据回查规则不受影响。
        输入为英文问题；此底层方法不调用 API，便于离线对照。
        """
        k = self.k if k is None else k
        if isinstance(k, bool) or not isinstance(k, int) or k < 1:
            raise ValueError("k must be a positive integer")
        k = min(k, len(self.articles))
        queries = retrieval_queries(question, expand=expand,
                                    aliases=getattr(self, "alias_expansion", False))
        if len(queries) == 1:
            return self._retrieve_query(queries[0], k)
        rankings = [self._retrieve_query(query, len(self.articles)) for query in queries]
        return merge_query_rankings(rankings, k)

    def _retrieve_query(self, retrieval_query: str, k: int) -> list[dict]:
        """Score one query using the existing dense/BM25/hybrid configuration."""
        dense_distance = [None] * len(self.articles)
        dense_scores = None
        best_chunks = [None] * len(self.articles)
        if self.retrieval_mode != "bm25":
            query_vec = self.model.encode([retrieval_query])
            # Aggregate every chunk before selecting distinct documents.
            distances, indices = self.index.search(query_vec, self.index.ntotal)
            dense_distance = [float("inf")] * len(self.articles)
            for dist, chunk_index in zip(distances[0], indices[0]):
                if chunk_index >= 0:
                    chunk_index = int(chunk_index)
                    article_index = self.chunk_article_indices[chunk_index]
                    value = float(dist)
                    previous = best_chunks[article_index]
                    if (value < dense_distance[article_index] or
                        (value == dense_distance[article_index] and (previous is None or chunk_index < previous))):
                        dense_distance[article_index] = value
                        best_chunks[article_index] = chunk_index
            dense_scores = [-d for d in dense_distance]

        bm25_scores = None
        fused_scores = None
        if self.retrieval_mode in {"bm25", "hybrid"}:
            bm25_scores = self.bm25.get_scores(retrieval_query)

        if self.retrieval_mode == "dense":
            order = top_k(dense_scores, k)
        elif self.retrieval_mode == "bm25":
            order = top_k(bm25_scores, k)
        else:
            fused_scores = fuse_scores(dense_scores, bm25_scores, self.alpha)
            order = top_k(fused_scores, k)

        results = []
        for idx in order:
            article = dict(self.articles[idx])
            article["distance"] = dense_distance[idx] if self.retrieval_mode != "bm25" else None
            article["dense_score"] = dense_scores[idx] if self.retrieval_mode != "bm25" else None
            article["bm25_score"] = bm25_scores[idx] if bm25_scores is not None else None
            article["fused_score"] = fused_scores[idx] if fused_scores is not None else None
            article["retrieval_source"] = self.retrieval_mode
            article["chunk_count"] = self.article_chunk_counts[idx]
            article["best_chunk"] = None
            if self.retrieval_mode != "bm25" and self.chunking_strategy != "none":
                chunk = self.chunks[best_chunks[idx]]
                article["best_chunk"] = {key: chunk[key] for key in
                    ("chunk_id", "start_char", "end_char", "token_count")}
            results.append(article)
        return results

    def answer(self, question: str, qid: str | None = None) -> dict:
        queries = retrieval_queries(question, aliases=getattr(self, "alias_expansion", False))
        try:
            retrieved = self.retrieve(question)
        except Exception as exc:
            raise RetrievalError("Could not search the selected corpus") from exc
        prompt = build_structured_prompt(question, retrieved)
        sources = {str(article["pmid"]): article for article in retrieved}
        retrieved_pmids = list(sources)
        out, attempts = _generate_answer(prompt, self.api_key)
        last_attempt = attempts[-1] if attempts else {"prompt": None, "error_type": "api_configuration"}
        parse_error = last_attempt.get("parse_error")
        if out is None:
            status = "parse_failed" if parse_error else "api_error"
            out = {"answer": "The response could not be validated. Please retry." if parse_error else "",
                   "answer_status": None, "question_type": None}
        else:
            status = "success"

        evidence, evidence_validation = validate_evidence(
            out.get("evidence", []), retrieved_pmids,
            {pmid: article["abstract"] for pmid, article in sources.items()}
        )
        for entry in evidence:
            source = sources[entry["pmid"]]
            entry["title"] = source.get("title") or ""
            year = source.get("year")
            entry["year"] = str(year) if year else None

        result = {
            "schema_version": 2,
            "generation_prompt": last_attempt["prompt"],
            "qid": qid,
            "question": question,
            "question_type": out["question_type"],
            "retrieval_status": "success",
            "answer": out["answer"],
            "retrieval_query": "\n".join(queries),
            "retrieval_queries": queries,
            "retrieval_merge": "best_rank" if len(queries) > 1 else "single_query",
            "retrieval_config": getattr(self, "retrieval_config", None),
            "retrieved_articles": retrieved,
            "answer_status": out["answer_status"],
            "compound": out.get("compound"),
            "target": out.get("target"),
            "confidence": out.get("confidence"),
            "limitations": out.get("limitations"),
            "disclaimer": out.get("disclaimer"),
            "retrieved_pmids": retrieved_pmids,
            "evidence": evidence,
            "contradictory_evidence": out.get("contradictory_evidence", []),
            "citation_check": check_citations(out["answer"], retrieved_pmids, self.corpus_pmids),
            "evidence_validation": evidence_validation,
            "citation_consistency": (
                check_answer_evidence(out["answer"], evidence, out["answer_status"])
                if status == "success" else None
            ),
            "claim_bindings": (
                check_claim_bindings(out["answer"], evidence) if status == "success" else None
            ),
            "parse_error": parse_error,
            "processing_status": status,
            "error_type": last_attempt["error_type"],
            "attempts": attempts,
        }
        result["validation_status"] = validation_status(result)
        return result
