"""离线扫描：查询扩展改前（expand=False）vs 改后（expand=True）的检索对比。

不调用 LLM，只算检索层指标。用于验证 Q14 两篇 gold 是否进 top-5，
以及确认其它可答题没有 gold 掉出 top-5（防回归）。

用法（WSL）：
    ~/venv/bin/python scripts/scan_query_expansion.py
"""

from __future__ import annotations

import csv
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.evaluation.metrics import retrieval_metrics, split_list
from src.pipeline import LiteratureQAPipeline
from src.retrieval.query_expansion import expand_query


def narrow_expand(question: str) -> str:
    """窄触发：只有「对乙酰氨基酚 + 肝 + 机制(how/why/mechanism)」同时命中才扩。"""
    q = (question or "").lower()
    has_drug = "paracetamol" in q or "acetaminophen" in q
    has_liver = any(t in q for t in (
        "liver injury", "hepatic injury", "hepatotox", "hepatic necrosis",
        "liver damage", "liver failure"))
    has_how = any(t in q for t in ("mechanism", "how", "why", "pathogenesis", "cause"))
    if has_drug and has_liver and has_how:
        return question + (" acetaminophen overdosage poisoning hepatotoxicity "
                           "liver necrosis acute liver failure ALF toxic metabolite "
                           "reactive metabolite metabolite exhaust")
    return question

GOLD_CSV = ROOT / "data/gold_set/questions_v0.csv"
SPLIT_CSV = ROOT / "data/gold_set/split_v1.csv"


def load_gold() -> dict[str, dict]:
    rows = list(csv.DictReader(open(GOLD_CSV, encoding="utf-8")))
    out = {}
    for r in rows:
        qid = next(v for k, v in r.items() if "qid" in k).strip().strip('"')
        out[qid] = r
    return out


def load_dev_qids() -> list[str]:
    rows = list(csv.DictReader(open(SPLIT_CSV, encoding="utf-8")))
    return [r["qid"].strip() for r in rows if r["split"].strip() == "dev"]


def main() -> None:
    gold = load_gold()
    dev_qids = load_dev_qids()

    # 可答题：非拒答且有 gold_pmids
    answerable = []
    for qid in dev_qids:
        row = gold[qid]
        if row.get("should_abstain", "0").strip() == "1":
            continue
        if split_list(row.get("gold_pmids", "")):
            answerable.append(qid)
    answerable.sort()

    print(f"可答题数量（dev 非拒答且有 gold）：{len(answerable)}")
    pipe = LiteratureQAPipeline(k=5, retrieval_mode="hybrid", alpha=0.6)

    strategies = {
        "baseline(无扩展)": lambda q: pipe.retrieve(q, expand=False),
        "broad(见词就扩)": lambda q: pipe.retrieve(q, expand=True),
        "narrow(窄触发)": lambda q: pipe.retrieve(q, expand=False),
    }

    # narrow 用自定义窄触发，直接改检索 query：这里单独处理
    results = {}
    for name, fn in strategies.items():
        rows = []
        per = {}
        for qid in answerable:
            row = gold[qid]
            g = split_list(row["gold_pmids"])
            if name == "narrow(窄触发)":
                # 手动按窄触发扩 query，再走 dense+bm25 打分
                eq = narrow_expand(row["question_en"])
                rq = pipe.retrieve(eq, expand=False)
            else:
                rq = fn(row["question_en"])
            ra = [a["pmid"] for a in rq]
            rows.append(retrieval_metrics(g, ra))
            per[qid] = ra
        results[name] = {"rows": rows, "per": per}

    def agg(rows):
        return {
            "hit": sum(1 for r in rows if r["hit"]) / len(rows),
            "recall": sum(r["recall"] for r in rows) / len(rows),
            "mrr": sum(r["mrr"] for r in rows) / len(rows),
        }

    print("\n=== 聚合对比（三策略，35 题） ===")
    print(f"{'指标':<12}" + "".join(f"{k:<22}" for k in strategies))
    keys = list(strategies)
    for metric, label in (("hit", "hit@5"), ("recall", "recall@5"), ("mrr", "MRR@5")):
        print(f"{label:<12}" + "".join(
            f"{agg(results[k]['rows'])[metric]:.4f}               " for k in keys))

    print("\n=== 各策略下 gold 掉出 top-5 的题（对比 baseline） ===")
    base = {q: results["baseline(无扩展)"]["per"][q] for q in answerable}
    for name in ("broad(见词就扩)", "narrow(窄触发)"):
        gained = []
        lost = []
        for qid in answerable:
            g = split_list(gold[qid]["gold_pmids"])
            b_hit = set(g) & set(base[qid])
            n_hit = set(g) & set(results[name]["per"][qid])
            if n_hit - b_hit:
                gained.append((qid, sorted(b_hit), sorted(n_hit)))
            if b_hit - n_hit:
                lost.append((qid, sorted(b_hit), sorted(n_hit)))
        print(f"\n[{name}] 变好 {len(gained)} 题、变差 {len(lost)} 题")
        for qid, bh, nh in lost:
            print(f"  变差 {qid}: gold命中 {bh} -> {nh}")
        for qid, bh, nh in gained:
            print(f"  变好 {qid}: gold命中 {bh} -> {nh}")

    print("\n=== Q14 明细 ===")
    g = split_list(gold["Q14"]["gold_pmids"])
    for name in strategies:
        ra = results[name]["per"]["Q14"]
        ranks = {p: i + 1 for i, p in enumerate(ra)}
        print(f"{name:<14} top-5: {ra}")
        print("      gold 排名: " + ", ".join(
            f"{p}=第{ranks[p]}名" if p in ranks else f"{p}=未进top-5" for p in g))


if __name__ == "__main__":
    main()
