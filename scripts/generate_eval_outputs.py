"""批量生成题库回答，写入 JSONL，供 scripts/run_eval.py 评测。

用法（项目根目录下）：
    ~/venv/bin/python scripts/generate_eval_outputs.py --qids Q01-Q10
    ~/venv/bin/python scripts/generate_eval_outputs.py --all

输出默认写到 data/eval/system_outputs.jsonl，一行一道题，字段契约见
scripts/run_eval.py 开头说明。重复运行会覆盖旧文件。
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

from src.evaluation.metrics import processing_failure  # noqa: E402

DEFAULT_GOLD = ROOT / "data/gold_set/questions_v1.csv"
DEFAULT_OUT = ROOT / "data/eval/system_outputs.jsonl"


def parse_qids(spec: str, available: list[str]) -> list[str]:
    """支持 'Q01-Q10'、'Q01,Q03'、'all' 三种写法。"""
    if spec.strip().lower() == "all":
        return available

    wanted: list[str] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            left, right = part.split("-", 1)
            m1, m2 = re.search(r"(\d+)", left), re.search(r"(\d+)", right)
            if not (m1 and m2):
                raise SystemExit(f"无法解析题号范围：{part}")
            prefix = re.sub(r"\d+", "", left)
            for n in range(int(m1.group(1)), int(m2.group(1)) + 1):
                wanted.append(f"{prefix}{n:02d}")
        else:
            wanted.append(part)

    unknown = [q for q in wanted if q not in available]
    if unknown:
        raise SystemExit(f"gold set 里没有这些题号：{unknown}")
    return list(dict.fromkeys(wanted))


def main() -> int:
    parser = argparse.ArgumentParser(description="批量生成评测用系统输出")
    parser.add_argument("--qids", default=None,
                        help="如 Q01-Q10 或 Q01,Q03；默认 Q01-Q10（给 --split 时默认该子集全部）")
    parser.add_argument("--all", action="store_true", help="生成全部题目")
    parser.add_argument("--split", choices=["dev", "test"], default=None,
                        help="只生成 dev/test 子集（读 data/gold_set/split_v1.csv）")
    parser.add_argument("--gold", type=Path, default=DEFAULT_GOLD)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()

    from src.pipeline import LiteratureQAPipeline, RetrievalError

    with open(args.gold, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    by_qid = {r["qid"]: r for r in rows}

    if args.split:
        split_csv = ROOT / "data/gold_set/split_v1.csv"
        if not split_csv.exists():
            raise SystemExit(f"拆分文件不存在：{split_csv}（先检查固定划分文件；生成工具为 scripts/maintenance/make_split.py）")
        with open(split_csv, encoding="utf-8-sig") as f:
            split_rows = list(csv.DictReader(f))
        allowed = {r["qid"] for r in split_rows if r["split"] == args.split}
        by_qid = {q: r for q, r in by_qid.items() if q in allowed}

    # 指定 --split 时，默认题目范围改为整个子集。
    if args.all or (args.split and args.qids is None):
        qids = parse_qids("all", list(by_qid))
    else:
        qids = parse_qids(args.qids or "Q01-Q10", list(by_qid))

    if not qids:
        parser.error("没有符合条件的题目")
    print(f"将生成 {len(qids)} 道题的系统输出：{qids[0]} … {qids[-1]}")
    pipeline = LiteratureQAPipeline()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    started = time.time()
    n_cited = n_valid = 0
    failed: list[tuple[str, str]] = []

    with open(args.out, "w", encoding="utf-8") as f:
        for i, qid in enumerate(qids, start=1):
            row = by_qid[qid]
            question = row["question_en"]
            t0 = time.time()
            try:
                result = pipeline.answer(question, qid=qid)
            except Exception as exc:
                failure = "retrieval_error" if isinstance(exc, RetrievalError) else "internal_error"
                result = {
                    "qid": qid,
                    "question": question,
                    "answer": "The request could not be completed.",
                    "answer_status": None,
                    "compound": "",
                    "target": None,
                    "confidence": None,
                    "limitations": "",
                    "disclaimer": "",
                    "retrieved_pmids": [],
                    "retrieval_status": "failed" if failure == "retrieval_error" else "unknown",
                    "evidence": [],
                    "contradictory_evidence": [],
                    "citation_check": {
                        "n_cited": 0, "valid": [], "in_corpus_not_retrieved": [],
                        "fabricated": [], "citation_accuracy": None,
                        "fabrication_rate": None,
                    },
                    "evidence_validation": None,
                    "claim_bindings": None,
                    "parse_error": None,
                    "processing_error": f"{type(exc).__name__}: {exc}",
                    "processing_status": failure,
                    "error_type": type(exc).__name__,
                    "validation_status": "failed",
                    "attempts": [],
                }
            if failure := processing_failure(result):
                failed.append((qid, failure))
            result["latency_s"] = round(time.time() - t0, 2)
            f.write(json.dumps(result, ensure_ascii=False) + "\n")
            f.flush()

            check = result["citation_check"]
            n_cited += check["n_cited"]
            n_valid += len(check["valid"])
            acc = "N/A" if check["citation_accuracy"] is None else f"{check['citation_accuracy']:.0%}"
            print(f"[{i}/{len(qids)}] {qid}  status={str(result['answer_status']):22s} "
                  f"citations={check['n_cited']} acc={acc}  {result['latency_s']}s")

    elapsed = time.time() - started
    print(f"\n完成：{len(qids)} 道题，用时 {elapsed:.1f}s，输出 {args.out}")
    if n_cited:
        print(f"整体引用准确率：{n_valid}/{n_cited} = {n_valid / n_cited:.0%}")
    if failed:
        print(f"运行异常 {len(failed)} 道（已写失败记录，可重跑）：")
        for qid, exc_name in failed:
            print(f"  - {qid}: {exc_name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
