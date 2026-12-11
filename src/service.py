"""构建问答流水线，并保留界面与导出需要的来源信息。"""

from __future__ import annotations

import time
import os

from src.pipeline import (LiteratureQAPipeline, DEFAULT_MODEL, DEFAULT_CHUNKING_STRATEGY,
                          DEFAULT_CHUNK_LIMIT, DEFAULT_CHUNK_OVERLAP)
from src.binding_repair import repair_claim_bindings

DEFAULT_K = 5
DEFAULT_RETRIEVAL_MODE = "hybrid"
DEFAULT_ALPHA = 0.6


def create_pipeline(
    retrieval_mode: str = DEFAULT_RETRIEVAL_MODE,
    k: int = DEFAULT_K,
    alpha: float = DEFAULT_ALPHA,
    chunking_strategy: str = DEFAULT_CHUNKING_STRATEGY,
    chunk_limit: int = DEFAULT_CHUNK_LIMIT,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
    **kwargs,
) -> LiteratureQAPipeline:
    """构建流水线；其余参数透传给 LiteratureQAPipeline。"""
    if "model_name" not in kwargs and os.environ.get("LITERATURE_MODEL_PATH"):
        kwargs["model_name"] = os.environ["LITERATURE_MODEL_PATH"]
    return LiteratureQAPipeline(
        retrieval_mode=retrieval_mode, k=k, alpha=alpha,
        chunking_strategy=chunking_strategy, chunk_limit=chunk_limit,
        chunk_overlap=chunk_overlap, **kwargs
    )


def answer_question(
    pipeline: LiteratureQAPipeline,
    question: str,
    qid: str | None = None,
    include_retrieved: bool = True,
) -> dict:
    """回答一题，并附带 UI 展示所需的信息。

    返回值在 pipeline.answer 的基础上增加：
    - latency_s：端到端耗时（秒，含检索与模型调用）；
    - retrieved_articles：直接复用 answer 实际使用的文献摘要与各路得分（供界面展示，
      字段精简、数值转成原生 float，便于 JSON 序列化）。

    模型服务失败保留结构化错误与检索快照；检索异常仍由调用方处理。
    """
    started = time.perf_counter()
    result = pipeline.answer(question, qid=qid)
    result = repair_claim_bindings(result, getattr(pipeline, "api_key", None))
    if include_retrieved:
        result["retrieved_articles"] = [
            _slim_article(a) for a in result["retrieved_articles"]
        ]
    else:
        result.pop("retrieved_articles", None)
    result["latency_s"] = round(time.perf_counter() - started, 2)
    return result


def _slim_article(article: dict) -> dict:
    """只保留界面展示需要的文献字段，并把 numpy 数值转成原生 float。"""

    def _num(value):
        return None if value is None else float(value)

    return {
        "pmid": str(article.get("pmid", "")),
        "title": article.get("title", ""),
        "abstract": article.get("abstract", ""),
        "year": article.get("year", ""),
        "journal": article.get("journal", ""),
        "doi": article.get("doi", ""),
        "fused_score": _num(article.get("fused_score")),
        "dense_score": _num(article.get("dense_score")),
        "bm25_score": _num(article.get("bm25_score")),
        "retrieval_source": article.get("retrieval_source"),
        "query_ranks": article.get("query_ranks"),
        "best_query_index": article.get("best_query_index"),
        "chunk_count": article.get("chunk_count"),
        "best_chunk": article.get("best_chunk"),
    }
