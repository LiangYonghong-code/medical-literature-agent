"""评测指标 v1：检索、引用、拒答、结构化字段。

设计原则：纯函数、显式输入输出、不依赖 LLM，可单测、可复现。
LLM-as-a-Judge 的 faithfulness 放到 v2，不在这里。

输入约定
--------
- gold row：`data/gold_set/questions_v0.csv` 的一行（status=verified）；
- output：系统对一道题的实际输出，字段见 `scripts/run_eval.py` 的契约说明。

列表分隔符
----------
- PMID 列表、结构化字段多值：分号 `;`（内容里不会出现分号）；
- evidence_sentences：双竖线 `||`（原文句子可能含分号，不能用分号分隔）。
"""

from __future__ import annotations

import re

from .citation_check import check_citations

FIELD_SOURCES = {
    # gold CSV 列名 -> 输出 evidence 里的字段名
    "gold_study_type": "study_type",
    "gold_species_population": "species_or_population",
    "gold_result_direction": "result_direction",
}


def split_list(value: str, sep: str = ";") -> list[str]:
    return [x.strip() for x in (value or "").split(sep) if x.strip()]


def _mean(values: list[float]) -> float | None:
    return sum(values) / len(values) if values else None


def retrieval_metrics(gold_pmids: list[str], retrieved_pmids: list[str]) -> dict:
    """检索指标：hit@k、recall、MRR。gold 为空时返回 None，不参与平均。"""
    gold = list(dict.fromkeys(str(p) for p in gold_pmids))
    retrieved = list(dict.fromkeys(str(p) for p in retrieved_pmids))
    if not gold:
        return {"n_gold": 0, "n_hits": 0, "hit": None, "recall": None, "mrr": None}

    gold_set = set(gold)
    hits = [p for p in gold if p in set(retrieved)]
    mrr = 0.0
    for rank, pmid in enumerate(retrieved, start=1):
        if pmid in gold_set:
            mrr = 1.0 / rank
            break
    return {
        "n_gold": len(gold),
        "n_hits": len(hits),
        "hit": bool(hits),
        "recall": len(hits) / len(gold),
        "mrr": mrr,
    }


def abstention_result(gold_should_abstain: str, answer_status: str) -> dict:
    """拒答判定：gold 是否应拒答 vs 系统是否输出 insufficient_evidence。"""
    gold = str(gold_should_abstain).strip() == "1"
    pred = answer_status == "insufficient_evidence"
    if gold and pred:
        category = "tp"
    elif not gold and pred:
        category = "fp"
    elif gold and not pred:
        category = "fn"
    else:
        category = "tn"
    return {"correct": gold == pred, "category": category}


def set_prf(gold_values: set[str], pred_values: set[str]) -> dict:
    """集合级 precision / recall / F1 / exact match（用于结构化字段）。"""
    gold = {str(x).strip().lower() for x in gold_values if str(x).strip()}
    pred = {str(x).strip().lower() for x in pred_values if str(x).strip()}
    tp = len(gold & pred)
    fp = len(pred - gold)
    fn = len(gold - pred)

    precision = tp / (tp + fp) if (tp + fp) else (1.0 if not gold else 0.0)
    recall = tp / (tp + fn) if (tp + fn) else 1.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    return {
        "tp": tp, "fp": fp, "fn": fn,
        "precision": precision, "recall": recall, "f1": f1,
        "exact": gold == pred,
    }


def _evidence_values(evidence: list[dict], key: str) -> set[str]:
    return {str(ev.get(key, "")) for ev in evidence if ev.get(key)}


# ---------------------------------------------------------------------------
# 按 PMID 对齐的字段评测（2026-11-18 口径修正）
#
# 背景：旧口径把"整题所有 evidence 的字段值"混成一个集合，与 gold 的
# "最小支撑集（gold_pmids）"做集合比较。模型多引一篇正确但不在 gold 里的
# 文献，就被算 precision 扣分。新口径只比 gold_pmid 对应的 evidence，
# 多引的文献不参与字段比较。
#
# species_or_population 用软匹配（粒度差异不算错）；study_type / result_direction
# 用精确匹配（枚举值）。result_direction 不豁免 not_reported：gold 标 not_reported
# 而模型填了具体方向，仍如实计入（这是"过度断言"信号，不该被豁免掩盖）。
# ---------------------------------------------------------------------------

# species 软匹配的停用词：去掉纯语法词与"未报告"相关词，保留 human/adults/
# rodents/offspring 等核心词。
_SPECIES_STOPWORDS = {
    "with", "and", "or", "in", "the", "of", "for", "a", "an", "at", "one",
    "not", "reported", "specified", "unknown",
    "patients", "subjects", "participants", "studies", "study",
    "species", "population", "populations",
}


def _norm_tokens(value: str) -> set[str]:
    s = re.sub(r"\([^)]*\)", " ", (value or "").lower())
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return {w for w in s.split() if w and w not in _SPECIES_STOPWORDS}


def species_match(gold: str, pred: str) -> bool:
    """species 软匹配：not_reported 只能精确等于 not_reported；否则 gold 的核心词
    必须都被 pred 覆盖（gold ⊆ pred）。"""
    g, p = (gold or "").strip().lower(), (pred or "").strip().lower()
    if g == "not_reported" or p == "not_reported":
        return g == p
    gt = _norm_tokens(g)
    if not gt:
        return False
    return gt.issubset(_norm_tokens(p))


def exact_match(gold: str, pred: str) -> bool:
    return (gold or "").strip().lower() == (pred or "").strip().lower()


def field_aligned_prf(
    gold_pmids: list[str],
    gold_values: list[str],
    evidence: list[dict],
    key: str,
    matcher,
) -> dict:
    """按 gold_pmid 对齐逐条比较字段，返回 tp/fp/fn/P/R/F1/exact。

    gold_values 与 gold_pmids 的关系：1 个值适用于全部，或与 PMID 一一对应
    （check_gold_set.py 已保证）。"""
    tp = fp = fn = 0
    for i, pmid in enumerate(gold_pmids):
        gv = gold_values[i] if len(gold_values) == len(gold_pmids) else gold_values[0]
        preds = {
            str(ev.get(key, "")).strip().lower()
            for ev in evidence
            if str(ev.get("pmid", "")).strip() == pmid and ev.get(key)
        }
        if any(matcher(gv, p) for p in preds):
            tp += 1
            fp += max(0, len(preds) - 1)  # 同一 PMID 多余的 pred 值计 fp
        else:
            fn += 1
            fp += len(preds)

    precision = tp / (tp + fp) if (tp + fp) else None
    recall = tp / (tp + fn) if (tp + fn) else None
    f1 = (2 * precision * recall / (precision + recall)) if precision and recall else None
    return {
        "tp": tp, "fp": fp, "fn": fn,
        "precision": precision, "recall": recall, "f1": f1,
        "exact": fn == 0 and fp == 0,
    }


def evaluate(gold_rows: list[dict], outputs: dict[str, dict], corpus_pmids: list[str]) -> dict:
    """对一批 gold 行与系统输出做整体评测，返回 summary + per_question。"""
    corpus = [str(p) for p in corpus_pmids]
    per_question: dict[str, dict] = {}
    missing: list[str] = []

    retrieval_items: list[dict] = []
    citation_totals = {"n_cited": 0, "valid": 0, "not_retrieved": 0, "fabricated": 0}
    abstention_counts = {"tp": 0, "fp": 0, "tn": 0, "fn": 0}
    field_prf: dict[str, list[dict]] = {col: [] for col in FIELD_SOURCES}
    answer_status_counts: dict[str, int] = {}
    processing_failures: list[str] = []

    for row in gold_rows:
        qid = row["qid"]
        output = outputs.get(qid)
        if output is None:
            missing.append(qid)
            continue

        retrieved = output.get("retrieved_pmids", [])
        item: dict = {"qid": qid}

        # 1) 检索
        if row.get("should_abstain") != "1" and split_list(row.get("gold_pmids", "")):
            rm = retrieval_metrics(split_list(row["gold_pmids"]), retrieved)
            item["retrieval"] = rm
            retrieval_items.append(rm)

        # 2) 引用
        cm = check_citations(output.get("answer", ""), retrieved, corpus)
        item["citation"] = cm
        citation_totals["n_cited"] += cm["n_cited"]
        citation_totals["valid"] += len(cm["valid"])
        citation_totals["not_retrieved"] += len(cm["in_corpus_not_retrieved"])
        citation_totals["fabricated"] += len(cm["fabricated"])

        # 3) 拒答
        failed = (bool(output.get("parse_error"))
                  or output.get("processing_status") in {"parse_failed", "api_error"})
        status = "processing_failed" if failed else output.get("answer_status", "answered")
        answer_status_counts[status] = answer_status_counts.get(status, 0) + 1
        if failed:
            processing_failures.append(qid)
            item["abstention"] = {"correct": None, "category": "not_evaluated"}
        else:
            ar = abstention_result(row.get("should_abstain", "0"), status)
            item["abstention"] = ar
            abstention_counts[ar["category"]] += 1

        # 4) 结构化字段（拒答题跳过；按 gold_pmid 对齐）
        if row.get("should_abstain") != "1":
            evidence = output.get("evidence", [])
            gold_pmids = split_list(row.get("gold_pmids", ""))
            if gold_pmids:
                for col, key in FIELD_SOURCES.items():
                    gold_values = split_list(row.get(col, ""))
                    if not gold_values:
                        continue
                    matcher = species_match if col == "gold_species_population" else exact_match
                    field_prf[col].append(
                        field_aligned_prf(gold_pmids, gold_values, evidence, key, matcher)
                    )

        per_question[qid] = item

    n_eval = len(per_question)
    n_abstain = sum(abstention_counts.values())

    citation_accuracy = (
        citation_totals["valid"] / citation_totals["n_cited"]
        if citation_totals["n_cited"] else None
    )
    fabrication_rate = (
        citation_totals["fabricated"] / citation_totals["n_cited"]
        if citation_totals["n_cited"] else None
    )

    field_summary = {}
    for col, scores in field_prf.items():
        tp = sum(s["tp"] for s in scores)
        fp = sum(s["fp"] for s in scores)
        fn = sum(s["fn"] for s in scores)
        precision = tp / (tp + fp) if (tp + fp) else None
        recall = tp / (tp + fn) if (tp + fn) else None
        f1 = (2 * precision * recall / (precision + recall)) if precision and recall else None
        field_summary[col] = {
            "n": len(scores),
            "exact_match_rate": _mean([1.0 if s["exact"] else 0.0 for s in scores]),
            "precision": precision,
            "recall": recall,
            "f1": f1,
        }

    summary = {
        "n_gold": len(gold_rows),
        "n_evaluated": n_eval,
        "missing_outputs": missing,
        "processing": {
            "n_outputs": n_eval,
            "n_failed": len(processing_failures),
            "failed_qids": processing_failures,
            "success_rate": (n_eval - len(processing_failures)) / n_eval if n_eval else None,
        },
        "retrieval": {
            "n": len(retrieval_items),
            "hit_rate": _mean([1.0 if r["hit"] else 0.0 for r in retrieval_items]),
            "mean_recall": _mean([r["recall"] for r in retrieval_items]),
            "mrr": _mean([r["mrr"] for r in retrieval_items]),
        },
        "citation": {
            **citation_totals,
            "citation_accuracy": citation_accuracy,
            "fabrication_rate": fabrication_rate,
        },
        "abstention": {
            "n": n_abstain,
            "accuracy": (abstention_counts["tp"] + abstention_counts["tn"]) / n_abstain if n_abstain else None,
            **abstention_counts,
        },
        "answer_status": answer_status_counts,
        "fields": field_summary,
    }
    return {"summary": summary, "per_question": per_question}
