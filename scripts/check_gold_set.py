"""校验 gold set CSV 的结构与基本一致性。

用法（项目根目录下）：
    ~/venv/bin/python scripts/check_gold_set.py

检查项：
- qid 唯一；
- candidate_pmids / gold_pmids 里的 PMID 都存在于本地语料；
- 标为 should_abstain=1 的行不应填 gold_pmids；
- status=verified 的行，reference_answer / gold_pmids / evidence_sentences 不能为空；
- 只要行内有标注内容（draft 也算），就检查分隔符、数量、枚举值；
- verified 行的 annotator 不能仍是 AI（必须本人签字）。
"""

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GOLD_CSV = ROOT / "data/gold_set/questions_v0.csv"
RAW_JSON = ROOT / "data/raw/pubmed_articles.json"

REQUIRED_WHEN_VERIFIED = [
    "reference_answer", "gold_pmids", "evidence_sentences",
    "gold_study_type", "gold_species_population", "gold_result_direction",
]
ALLOWED_STUDY_TYPES = {
    "RCT", "meta-analysis", "systematic_review", "narrative_review", "cohort",
    "case-control", "cross-sectional", "animal_in_vivo", "in_vitro",
    "case_report", "protocol", "other", "not_reported",
}
ALLOWED_DIRECTIONS = {"increase", "decrease", "no_difference", "mixed", "not_reported"}
ALLOWED_QUESTION_TYPES = {
    "efficacy", "pharmacokinetics", "safety", "clinical_use",
    "mechanism", "overdose_management", "pregnancy_child", "other",
}
ALLOWED_STATUS = {"todo", "draft", "verified"}


def split_list(value: str) -> list[str]:
    """结构化字段/PMID 多值：分号分隔。"""
    return [x.strip() for x in value.split(";") if x.strip()]


def split_sentences(value: str) -> list[str]:
    """证据句多值：双竖线分隔（原文句子本身可能含分号）。"""
    return [x.strip() for x in value.split("||") if x.strip()]


def load_corpus() -> dict[str, str]:
    """pmid -> abstract，用于逐字回查证据句。"""
    with open(RAW_JSON, encoding="utf-8") as f:
        return {str(a["pmid"]): a.get("abstract", "") for a in json.load(f)}


def main() -> int:
    corpus = load_corpus()
    with open(GOLD_CSV, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    issues = []
    seen = set()
    for r in rows:
        q = r["qid"]
        if q in seen:
            issues.append(f"{q}: 重复 qid")
        seen.add(q)

        for p in filter(None, (x.strip() for x in r["candidate_pmids"].split(";"))):
            if p not in corpus:
                issues.append(f"{q}: candidate pmid {p} 不在本地语料")

        if r["status"] not in ALLOWED_STATUS:
            issues.append(f"{q}: 未识别的 status={r['status']}")
        if r["question_type"] not in ALLOWED_QUESTION_TYPES:
            issues.append(f"{q}: 未识别的 question_type={r['question_type']}")
        if r["should_abstain"] not in {"0", "1"}:
            issues.append(f"{q}: should_abstain 只能是 0 或 1")

        if r["should_abstain"] == "1" and r["gold_pmids"].strip():
            issues.append(f"{q}: 标为应拒答，却填了 gold_pmids")

        if r["status"] == "verified":
            required = list(REQUIRED_WHEN_VERIFIED)
            if r["should_abstain"] == "1":
                required = ["reference_answer"]  # 拒答题只需写清为什么答不了
            for field in required:
                if not r[field].strip():
                    issues.append(f"{q}: status=verified 但 {field} 为空")
            # 人工签字：verified 行不能由 AI 初稿直接升格
            if "ai" in r["annotator"].lower():
                issues.append(f"{q}: status=verified 但 annotator={r['annotator']!r}，"
                              "需由本人核对后改成自己的名字")

        # 只要这一行有标注内容，就检查格式（draft 也要查）
        has_content = any(r[f].strip() for f in (
            "reference_answer", "gold_pmids", "evidence_sentences",
            "gold_study_type", "gold_species_population", "gold_result_direction",
        ))
        if has_content:
            # 中文分号是最高频的隐形错误：程序只认英文 ;
            for field in ["gold_pmids", "gold_study_type",
                          "gold_species_population", "gold_result_direction"]:
                if "；" in r[field]:
                    issues.append(f"{q}: {field} 使用了中文分号；请改成英文 ;")

            n_gold = len([x for x in re.split(r"[;；]", r["gold_pmids"]) if x.strip()])
            n_sent = len(split_sentences(r["evidence_sentences"]))
            if n_gold and n_sent and n_gold != n_sent:
                issues.append(f"{q}: gold_pmids({n_gold}) 与 evidence_sentences({n_sent}) 数量不一致")

            # gold PMID 必须真的在语料里，且是裸数字
            for p in split_list(r["gold_pmids"]):
                if not p.isdigit():
                    issues.append(f"{q}: gold_pmid {p!r} 不是裸数字")
                elif p not in corpus:
                    issues.append(f"{q}: gold_pmid {p} 不在本地语料")

            # 证据句逐字回查：同一 PMID 的多段不连续原文用 [...] 连接
            for p, e in zip(split_list(r["gold_pmids"]),
                            split_sentences(r["evidence_sentences"])):
                if p not in corpus:
                    continue
                for part in re.split(r"\s*\[\.\.\.\]\s*", e):
                    part = part.strip()
                    if part and part not in corpus[p]:
                        issues.append(
                            f"{q}/{p}: 证据段不是摘要原文：{part[:70]!r}…"
                        )

            # 结构化字段：要么 1 个值适用于全部，要么与 PMID 一一对应
            for field in ["gold_study_type", "gold_species_population", "gold_result_direction"]:
                n_vals = len([x for x in r[field].split(";") if x.strip()])
                if n_vals and n_gold and n_vals not in (1, n_gold):
                    issues.append(f"{q}: {field} 有 {n_vals} 个值，"
                                  f"但 gold_pmids 有 {n_gold} 个（应填 1 个或一一对应）")

            for t in split_list(r["gold_study_type"]):
                if t not in ALLOWED_STUDY_TYPES:
                    issues.append(f"{q}: 未识别的 gold_study_type={t}")
            for d in split_list(r["gold_result_direction"]):
                if d not in ALLOWED_DIRECTIONS:
                    issues.append(f"{q}: 未识别的 gold_result_direction={d}")

    print(f"共 {len(rows)} 条")
    print("类型分布:", dict(Counter(r["question_type"] for r in rows)))
    print("难度分布:", dict(Counter(r["difficulty"] for r in rows)))
    print("状态分布:", dict(Counter(r["status"] for r in rows)))
    print(f"应拒答题: {sum(r['should_abstain'] == '1' for r in rows)} 条")

    if issues:
        print(f"\n发现 {len(issues)} 个问题：")
        for msg in issues:
            print("  -", msg)
        return 1

    print("\n校验通过。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
