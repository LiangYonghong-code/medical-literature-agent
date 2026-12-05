"""UI 与脚本共用的薄服务层：把流水线的构建和调用收在一处。

当前 Streamlit 直接 import 本模块（单进程，一条命令启动）。以后若要拆出
FastAPI 服务，只需新增 src/api.py 复用同一组函数，UI 的调用点不用改。
核心检索与生成逻辑仍在 src/pipeline.py，这里不复制、不改写。
"""

from __future__ import annotations

import time
import os

from src.pipeline import (LiteratureQAPipeline, DEFAULT_CHUNKING_STRATEGY,
                          DEFAULT_CHUNK_LIMIT, DEFAULT_CHUNK_OVERLAP)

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
    """构建流水线（加载 embedding 模型和索引，耗时数秒）。

    其余参数原样透传给 LiteratureQAPipeline（articles_path、api_key 等）。
    """
    # The cloud entry point supplies a pinned, fully downloaded model directory.
    # Explicit caller settings retain precedence; local runs keep their defaults.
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

    异常（网络/API key 缺失等）原样抛出，由调用方决定如何提示。
    """
    started = time.time()
    result = pipeline.answer(question, qid=qid)
    if include_retrieved:
        result["retrieved_articles"] = [
            _slim_article(a) for a in result["retrieved_articles"]
        ]
    else:
        result.pop("retrieved_articles", None)
    result["latency_s"] = round(time.time() - started, 2)
    return result


def _slim_article(article: dict) -> dict:
    """只保留界面展示需要的文献字段，并把 numpy 数值转成原生 float。"""

    def _num(value):
        return None if value is None else float(value)

    return {
        "pmid": str(article.get("pmid", "")),
        "title": article.get("title", ""),
        "abstract": article.get("abstract", ""),
        "fused_score": _num(article.get("fused_score")),
        "dense_score": _num(article.get("dense_score")),
        "bm25_score": _num(article.get("bm25_score")),
        "retrieval_source": article.get("retrieval_source"),
        "query_ranks": article.get("query_ranks"),
        "best_query_index": article.get("best_query_index"),
        "chunk_count": article.get("chunk_count"),
        "best_chunk": article.get("best_chunk"),
    }
