"""检查 PMID 是否来自检索结果。fabricated 仅表示不在本地语料，不能据此认定编号不存在；此检查不判断结论是否受证据支持。"""

from __future__ import annotations

import re

# 兼容 "PMID: 12345678"、"PMID 12345678"、"PMID：12345678"（中文冒号）等写法
_PMID_PATTERN = re.compile(
    r"\bPMIDs?\s*[:：]?\s*(\d{1,9}(?!\d)(?:\s*[,;，；]\s*\d{1,9}(?!\d))*)",
    re.IGNORECASE,
)


def extract_citations(answer: str) -> list[str]:
    """按出现顺序提取回答中的 PMID，重复的只保留第一次。"""
    return list(dict.fromkeys(
        pmid for group in _PMID_PATTERN.findall(answer)
        for pmid in re.findall(r"\d+", group)
    ))


def citation_occurrences(answer: str) -> list[dict]:
    """Keep repeated citations and offsets so each occurrence can be bound separately."""
    return [
        {"pmid": number.group(), "start": group.start(1) + number.start(),
         "end": group.start(1) + number.end()}
        for group in _PMID_PATTERN.finditer(answer)
        for number in re.finditer(r"\d+", group.group(1))
    ]


def check_citations(
    answer: str,
    retrieved_pmids: list[str],
    corpus_pmids: list[str],
) -> dict:
    """回查回答中的引用，返回可追溯/编造的分项统计。

    参数
    ----
    answer : LLM 的原始回答文本
    retrieved_pmids : 本次实际喂给模型的 PMID 列表（top-k 检索结果）
    corpus_pmids : 本地语料全部 PMID（用来区分"编造"和"没检索到"）

    返回字段
    --------
    n_cited : 引用总数
    valid : 可追溯的 PMID
    in_corpus_not_retrieved : 在语料但未检索到的 PMID
    fabricated : 语料中不存在的 PMID
    citation_accuracy : valid / n_cited（没有引用时为 None，避免 0/0 误导）
    fabrication_rate : fabricated / n_cited
    """
    cited = extract_citations(answer)
    retrieved = {str(p) for p in retrieved_pmids}
    corpus = {str(p) for p in corpus_pmids}

    valid = [p for p in cited if p in retrieved]
    in_corpus_not_retrieved = [p for p in cited if p in corpus and p not in retrieved]
    fabricated = [p for p in cited if p not in corpus]

    n = len(cited)
    return {
        "n_cited": n,
        "valid": valid,
        "in_corpus_not_retrieved": in_corpus_not_retrieved,
        "fabricated": fabricated,
        "citation_accuracy": (len(valid) / n) if n else None,
        "fabrication_rate": (len(fabricated) / n) if n else None,
    }


def format_report(result: dict) -> str:
    """把 check_citations 的结果格式化成终端可读的几行。"""
    acc = result["citation_accuracy"]
    fab = result["fabrication_rate"]
    acc_s = "N/A" if acc is None else f"{acc:.0%}"
    fab_s = "N/A" if fab is None else f"{fab:.0%}"
    lines = [
        f"引用总数: {result['n_cited']}",
        f"可追溯  : {len(result['valid'])} ({acc_s})  {result['valid']}",
        f"语料内未检索到: {len(result['in_corpus_not_retrieved'])}  {result['in_corpus_not_retrieved']}",
        f"编造(语料中不存在): {len(result['fabricated'])} ({fab_s})  {result['fabricated']}",
    ]
    return "\n".join(lines)
