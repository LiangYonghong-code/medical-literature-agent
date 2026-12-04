"""两路分数分别做 min-max 归一化，再按 dense 权重 alpha 融合。函数默认 0.7，流水线传入 0.6。"""

from __future__ import annotations


def minmax(values: list[float]) -> list[float]:
    """把一组分数线性缩放到 [0,1]；全相等时返回全 0。"""
    if not values:
        return []
    lo, hi = min(values), max(values)
    if hi - lo < 1e-12:
        return [0.0] * len(values)
    return [(v - lo) / (hi - lo) for v in values]


def fuse_scores(dense_scores: list[float], bm25_scores: list[float],
                alpha: float = 0.7) -> list[float]:
    """按文档顺序融合两路分数；dense_scores 必须是"越高越相关"（已取负距离）。"""
    if len(dense_scores) != len(bm25_scores):
        raise ValueError("两路分数长度不一致")
    if not 0.0 <= alpha <= 1.0:
        raise ValueError("alpha 必须在 [0,1] 之间")
    dense_norm = minmax(dense_scores)
    bm25_norm = minmax(bm25_scores)
    return [alpha * d + (1 - alpha) * b
            for d, b in zip(dense_norm, bm25_norm)]


def top_k(scores: list[float], k: int) -> list[int]:
    """返回分数最高的 k 个下标（同分时保持原顺序，稳定排序）。"""
    return sorted(range(len(scores)), key=lambda i: -scores[i])[:k]


def merge_query_rankings(rankings: list[list[dict]], k: int) -> list[dict]:
    """Merge full rankings from equivalent queries; keep each PMID only once.

    Sort by best rank, then rank sum, then PMID for a deterministic tie break.
    Keep component scores from the query giving the best rank; they are not a
    cross-query aggregate score. Every branch must rank the same corpus.
    """
    if not rankings:
        return []
    maps = [{str(doc["pmid"]): (rank, doc) for rank, doc in enumerate(docs, 1)}
            for docs in rankings]
    ids = set(maps[0])
    if any(len(m) != len(docs) or set(m) != ids for m, docs in zip(maps, rankings)):
        raise ValueError("Query rankings must contain the same unique PMIDs")
    merged = []
    for pmid in ids:
        ranks = [m[pmid][0] for m in maps]
        best_query = min(range(len(ranks)), key=lambda i: ranks[i])
        doc = dict(maps[best_query][pmid][1])
        doc["query_ranks"] = ranks
        doc["best_query_index"] = best_query
        merged.append(doc)
    merged.sort(key=lambda doc: (min(doc["query_ranks"]), sum(doc["query_ranks"]), str(doc["pmid"])))
    return merged[:k]
