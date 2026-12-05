"""摘要检索与结构化问答流水线，模型和索引供批量问答复用。"""

from __future__ import annotations

import json
from copy import deepcopy
import os
import urllib.request
from pathlib import Path

import faiss
from sentence_transformers import SentenceTransformer

from src.evaluation.citation_check import check_citations
from src.evaluation.answer_validation import check_answer_evidence, validation_status
from src.retrieval.bm25 import BM25Index
from src.retrieval.chunking_experiment import chunk_article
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

INSUFFICIENT_MARKER = "INSUFFICIENT EVIDENCE"


# 基础函数（纯函数，便于单测）

def load_articles(path: Path | str = DEFAULT_ARTICLES) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def build_text(article: dict) -> str:
    """整篇标题+摘要供 BM25 和历史不分块对照使用。"""
    return article["title"] + " " + article["abstract"]


def load_api_key(env_path: Path | str | None = None, key: str = "DEEPSEEK_API_KEY") -> str:
    """优先读环境变量，其次读项目根目录 .env。"""
    if os.environ.get(key):
        return os.environ[key]
    path = Path(env_path) if env_path else ROOT / ".env"
    if path.exists():
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith(f"{key}="):
                    return line.split("=", 1)[1]
    raise RuntimeError(f"找不到 API key：请设置环境变量 {key} 或在 {path} 中配置")


def build_prompt(question: str, retrieved: list[dict]) -> str:
    """把检索结果拼成 prompt；PMID 显式写进资料，避免模型编造引用。"""
    literature = [
        f"[PMID: {a['pmid']}] {a['title']}\n{a['abstract']}"
        for a in retrieved
    ]
    context = "\n\n".join(literature)
    return f"""请根据以下文献资料回答用户的问题，并在回答中标注引用来源（PMID）。

【文献资料】
{context}

【用户问题】
{question}

【引用规则】
1. 只能引用上方【文献资料】中出现的 PMID，不得引用任何未列出的编号；
2. 每个结论句末用 (PMID: xxxxx) 标注来源；
3. 如果资料不足以回答问题，请以 `{INSUFFICIENT_MARKER}:` 开头，简要说明缺什么，不要编造。

请用英文回答。
"""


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
        data = json.loads(resp.read().decode("utf-8"))
    choice = data["choices"][0]
    result = {"raw_output": choice["message"].get("content") or "",
              "finish_reason": choice.get("finish_reason"),
              "usage": data.get("usage", {})}
    return result if return_metadata else result["raw_output"]


def detect_answer_status(answer: str) -> str:
    """根据模型是否输出拒答标记判断状态。

    目前只区分 answered / insufficient_evidence；partially_answered 等
    结构化输出实现后再细化。
    """
    if answer.strip().upper().startswith(INSUFFICIENT_MARKER):
        return "insufficient_evidence"
    return "answered"


# 结构化输出 prompt（schema v1：回答层 + evidence[]）

def build_structured_prompt(question: str, retrieved: list[dict]) -> str:
    """让模型按 schema v1 输出 JSON（回答层 + evidence[]）。

    关键约束（与自由文本 prompt 一致，另加结构化）：
    - PMID 显式写进资料，只能引用列出的 PMID；
    - evidence[].evidence_sentence 必须逐字从摘要原文复制，不得改写；
    - 证据不足时 answer_status=insufficient_evidence；正文引用的背景 PMID 放进
      evidence[]（背景角色，非直接支撑，见 schema_v1_draft.md 第七节）。
    """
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
      "title": "文献标题",
      "year": "发表年，未知则 null",
      "study_type": "RCT|meta-analysis|systematic_review|narrative_review|cohort|case-control|cross-sectional|animal_in_vivo|in_vitro|case_report|protocol|other|not_reported",
      "species_or_population": "人群/物种，如 human adults、mice、HepG2 cells，未知填 not_reported",
      "intervention": "干预/暴露，未知 null",
      "dose": "剂量数值，未知 null",
      "dose_unit": "剂量单位，未知 null",
      "route": "给药途径，未知 null",
      "duration": "用药时长，未知 null",
      "endpoint": "研究终点，如 ALT、Cmax、疼痛评分",
      "result_direction": "increase|decrease|no_difference|mixed|not_reported",
      "result": "一句话结果（含关键数值）",
      "evidence_sentence": "支撑 result 的摘要原文，必须逐字复制，不得改写",
      "limitations": "该文献自身局限，未知 null"
    }}
  ],
  "contradictory_evidence": [],
  "confidence": "high|medium|low",
  "limitations": "本回答的整体局限",
  "disclaimer": "For literature research only; not a substitute for professional medical, pharmaceutical or toxicological judgement."
}}

【硬性规则】
1. 只能引用上方【文献资料】中出现的 PMID，不得引用任何未列出的编号；answer 正文里引用的每个 PMID 都必须在 evidence[] 里有对应条目，不得有正文引了但 evidence 里没有的 PMID；
2. evidence[].evidence_sentence 必须是从上方摘要里逐字复制的一句话，一字不改；
3. 资料不足以回答时，answer_status 填 insufficient_evidence，answer 说明缺什么、并说明资料实际讨论的对象/结局，不要编造；answer 里引用的 PMID 仍要放进 evidence[]（作为"为什么不足"的背景说明，不是直接支持结论的支撑证据）；
4. answer、result、limitations、disclaimer 用英文，evidence_sentence 保留摘要原文语言；
5. 回答简洁，answer 最多约 150 个英文单词，evidence 最多 8 条，优先选择直接支持问题的证据；确保 JSON 完整闭合。
6. result_direction 的判定要克制：只有当证据描述了"干预/暴露 → 结局"的方向性比较时才填 increase / decrease / no_difference / mixed；若证据是机制描述、历史叙述、描述性比例、或原文未报告方向，一律填 not_reported，不要硬编方向。
7. 研究对象与结局必须与问题严格一致，不得替换。资料不足以回答该问题，answer_status 填 insufficient_evidence，answer 说明资料实际讨论的是哪些对象/结局（引用相关 PMID 作背景说明并放进 evidence[]）。
8. 数值与单位必须忠实于源文，不得静默改写。若源文数值或单位疑似排版错误，不得悄悄改成"正确"值——result 保留源文原样，并在 answer 中明确标注"原文作 X，疑似排版错误，待核"。
9. 报告 NNT、NNH、相对风险等效应量时必须注明对照对象。当疗效与不良反应的对照对象不同时，必须分别标注，不得把两者并列而省略各自对照。
10. "未证实/无证据"不是方向性结果：unlikely、no compelling data、no evidence、unproven、insufficient evidence、not established、cannot be confirmed 等表述表示"缺乏证据证明有影响"，一律填 not_reported；禁止把它们写成 no_difference 或 decrease（那样会暗示有实测证据支持"无影响"或"下降"）。
11. evidence 的 result 只能陈述 evidence_sentence 里逐字包含的单一事实/单一数值；result 里每个关键数值或断言都必须能在 evidence_sentence 找到对应原文。若一条 result 要写多个事实，拆成多条 evidence（每条一个 result + 一个逐字句）。
"""


# 流水线对象：模型和索引只建一次，可连续回答多道题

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
    ):
        if retrieval_mode not in {"dense", "bm25", "hybrid"}:
            raise ValueError(f"未知 retrieval_mode={retrieval_mode!r}")
        if not 0.0 <= alpha <= 1.0:
            raise ValueError("alpha 必须在 [0,1] 之间")
        if chunking_strategy not in {"sentence", "none"}:
            raise ValueError("chunking_strategy 必须为 sentence 或 none")
        if not 0 <= chunk_overlap < chunk_limit:
            raise ValueError("Require 0 <= chunk_overlap < chunk_limit")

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
        # Experimental: keep opt-in pending review of English dev results.
        self.alias_expansion = alias_expansion
        self.chunking_strategy = chunking_strategy

        texts = [build_text(a) for a in self.articles]
        self.model = SentenceTransformer(model_name, local_files_only=local_files_only)
        model_limit = self.model.max_seq_length
        if chunking_strategy != "none" and chunk_limit > model_limit:
            raise ValueError("chunk_limit exceeds the embedding model input limit")
        self.chunks, self.chunk_article_indices, self.article_chunk_counts = [], [], []
        for article_index, article in enumerate(self.articles):
            if chunking_strategy == "none":
                group = [{"pmid": str(article["pmid"]), "chunk_id": f"{article['pmid']}:0",
                          "text": texts[article_index]}]
            else:
                group = chunk_article(article, self.model.tokenizer, strategy="sentence",
                                      model_limit=model_limit, chunk_limit=chunk_limit, overlap=chunk_overlap)
            self.chunks.extend(group)
            self.chunk_article_indices.extend([article_index] * len(group))
            self.article_chunk_counts.append(len(group))
        vectors = self.model.encode([c["text"] for c in self.chunks],
                                    batch_size=16, show_progress_bar=False)
        self.index = faiss.IndexFlatL2(vectors.shape[1])
        self.index.add(vectors)
        self.retrieval_config = {
            "chunking_strategy": chunking_strategy, "chunk_limit": chunk_limit,
            "chunk_overlap": chunk_overlap, "model_limit": model_limit,
            "document_count": len(self.articles), "chunk_count": len(self.chunks),
            "split_document_count": sum(n > 1 for n in self.article_chunk_counts),
            "dense_aggregation": "max_per_document", "bm25_input": "full_article",
            "generation_context": "full_abstract", "retrieval_mode": retrieval_mode,
            "alpha": alpha, "k": k, "alias_expansion": alias_expansion,
        }

        self.bm25 = None
        if retrieval_mode in {"bm25", "hybrid"}:
            self.bm25 = BM25Index(texts)

        self.api_key = api_key or load_api_key()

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
        k = min(k or self.k, len(self.articles))
        queries = retrieval_queries(question, expand=expand,
                                    aliases=getattr(self, "alias_expansion", False))
        if len(queries) == 1:
            return self._retrieve_query(queries[0], k)
        rankings = [self._retrieve_query(query, len(self.articles)) for query in queries]
        return merge_query_rankings(rankings, k)

    def _retrieve_query(self, retrieval_query: str, k: int) -> list[dict]:
        """Score one query using the existing dense/BM25/hybrid configuration."""
        query_vec = self.model.encode([retrieval_query])

        # Search all chunks before document-level fusion; a long article must
        # never consume multiple final document slots. Tie-break by source order.
        distances, indices = self.index.search(query_vec, self.index.ntotal)
        dense_distance = [float("inf")] * len(self.articles)
        best_chunks = [None] * len(self.articles)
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
        """回答一道题，返回 schema v1 的结构化输出（字段契约见 run_eval.py）。

        流程：检索 → 结构化 prompt → LLM 输出 JSON → 解析/归一化 → 证据回查。
        """
        queries = retrieval_queries(question, aliases=getattr(self, "alias_expansion", False))
        retrieved = self.retrieve(question)
        prompt = build_structured_prompt(question, retrieved)
        retrieved_pmids = [a["pmid"] for a in retrieved]
        attempts = []
        out = None
        parse_error = None
        for attempt in range(2):  # 解析失败最多重新生成一次。
            response = call_llm(prompt, self.api_key, max_tokens=3000,
                                return_metadata=True)
            raw = response["raw_output"]
            try:
                if response["finish_reason"] == "length":
                    raise ValueError("Output truncated: finish_reason=length")
                out = coerce_answer(parse_structured(raw))
            except ValueError as exc:
                parse_error = str(exc)
                error_type = ("truncated_output" if response["finish_reason"] == "length"
                              else "invalid_json" if isinstance(exc, json.JSONDecodeError)
                              else "schema_validation_error")
                attempts.append({**response, "error_type": error_type,
                                 "parse_error": parse_error})
                # 重试提示按错误类型给具体整改方向，避免模型重复同一个错误。
                if error_type == "truncated_output":
                    prompt += ("\n上次输出因长度被截断。请缩短 answer，并将 evidence "
                               "减少到最多 3 条，确保 JSON 完整闭合。")
                elif error_type == "invalid_json":
                    prompt += ("\n上次输出不是合法 JSON。请只输出一个完整 JSON 对象，"
                               "不要包含任何解释文字或代码围栏。")
                else:
                    prompt += ("\n上次输出未通过字段校验。请确保所有字段类型正确"
                               "（剂量/年份/PMID 用字符串或 null），并输出完整 JSON。")
            else:
                parse_error = None
                attempts.append({**response, "error_type": None, "parse_error": None})
                break
        if out is None:
            out = {
                "question": question,
                "question_type": "other",
                "answer": "The response could not be validated. Please retry.",
                "answer_status": None,
                "compound": "",
                "target": None,
                "evidence": [],
                "contradictory_evidence": [],
                "confidence": "low",
                "limitations": "",
                "disclaimer": "",
            }

        evidence, evidence_validation = validate_evidence(
            out.get("evidence", []), retrieved_pmids, self.abstract_map
        )

        result = {
            "qid": qid,
            "question": question,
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
                if not parse_error else None
            ),
            "parse_error": parse_error,
            "processing_status": "parse_failed" if parse_error else "success",
            "error_type": attempts[-1]["error_type"],
            "attempts": attempts,
        }
        result["validation_status"] = validation_status(result)
        return result
