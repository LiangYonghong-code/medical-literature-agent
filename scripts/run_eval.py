"""评测入口：gold set + 系统输出 -> 指标与程序校验报告。

用法（项目根目录下）：
    ~/venv/bin/python scripts/run_eval.py
    ~/venv/bin/python scripts/run_eval.py \
        --gold data/gold_set/questions_v1.csv \
        --outputs data/eval/system_outputs.jsonl

系统输出文件（JSONL，一行一道题）字段契约：
{
  "qid": "Q01",
  "answer": "……(PMID: 12345678)……",
  "answer_status": "answered",              // answered | partially_answered | insufficient_evidence | null(技术失败)
  "retrieved_pmids": ["12345678", "..."],   // 本次检索 top-k
  "evidence": [
    {"pmid": "12345678", "study_type": "narrative_review",
     "species_or_population": "human adults", "result_direction": "increase"}
  ],
  "processing_status": "success",          // 另有 parse_failed | api_error | retrieval_error | internal_error
  "retrieval_status": "success",           // success | failed | unknown（历史文件可缺省）
  "parse_error": null,                      // 解析失败原因；兼容历史技术失败记录
  "attempts": []                            // 每次调用原始输出/finish_reason/usage
}

只有 `status=verified` 的 gold 行参与评测；没有 verified 行时脚本会提示先标注。
评测会单独统计技术失败（processing），拒答准确率的分母不含技术失败题。
另汇总已保存的原文核验和回答绑定报告，缺失的历史检查记为未知。
题目通过率只以已检查且适用的题目为分母；证据通过率以有核验记录的原始证据条数为分母。
检索状态未知的失败题不算检索未命中。程序检查不代替语义 judge，见 docs/schema_v2.md。
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))

from src.evaluation.metrics import evaluate  # noqa: E402

DEFAULT_GOLD = ROOT / "data/gold_set/questions_v1.csv"
DEFAULT_OUTPUTS = ROOT / "data/eval/system_outputs.jsonl"
DEFAULT_REPORT = ROOT / "data/eval/report.json"
DEFAULT_CORPUS = ROOT / "data/raw/pubmed_articles.json"


def pct(x: float | None) -> str:
    return "N/A" if x is None else f"{x:.1%}"


def num(x: float | None) -> str:
    return "N/A" if x is None else f"{x:.3f}"


def load_gold(path: Path) -> list[dict]:
    with open(path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def load_outputs(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    outputs = {}
    with open(path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                raise SystemExit(f"{path}:{line_no} 不是合法 JSON：{exc}") from exc
            if "qid" not in item:
                raise SystemExit(f"{path}:{line_no} 缺少 qid 字段")
            outputs[item["qid"]] = item
    return outputs


def load_corpus_pmids(path: Path) -> list[str]:
    with open(path, encoding="utf-8") as f:
        return [str(a["pmid"]) for a in json.load(f)]


def print_report(summary: dict) -> None:
    print("=== 评测报告 ===")
    print(f"gold 条数: {summary['n_gold']}  已评测: {summary['n_evaluated']}  "
          f"缺失输出: {len(summary['missing_outputs'])}")
    if summary["missing_outputs"]:
        print("  缺失 qid:", ", ".join(summary["missing_outputs"]))

    p = summary.get("processing")
    if p:
        n_ok = p["n_outputs"] - p["n_failed"]
        print(f"\n[处理] 输出={p['n_outputs']}  成功={n_ok} ({pct(p['success_rate'])})  "
              f"技术失败={p['n_failed']}")
        if p["failed_qids"]:
            print("  失败 qid:", ", ".join(p["failed_qids"]))
        for status, qids in p.get("failures_by_status", {}).items():
            print(f"  {status}: {len(qids)} ({', '.join(qids)})")

    r = summary["retrieval"]
    print(f"\n[检索] n={r['n']}  hit@k={pct(r['hit_rate'])}  "
          f"recall={num(r['mean_recall'])}  MRR={num(r['mrr'])}")
    if r.get("unknown_qids"):
        print("  检索结果未知（不计入上述分母）:", ", ".join(r["unknown_qids"]))

    c = summary["citation"]
    print(f"\n[引用] 总数={c['n_cited']}  可追溯={c['valid']} ({pct(c['citation_accuracy'])})  "
          f"语料内未检索到={c['not_retrieved']}  语料外={c['fabricated']} ({pct(c['fabrication_rate'])})")

    checks = summary.get("program_checks", {})
    for key, label in (("verbatim", "原文核验"), ("claim_bindings", "回答绑定")):
        if key not in checks:
            continue
        check = checks[key]
        print(f"\n[{label}] 题目通过={check['n_passed']}/{check['n_checked']} "
              f"({pct(check['pass_rate'])})  失败={check['n_failed']}  "
              f"未知={check['n_not_checked']}  不适用={check['n_not_applicable']}")
        if key == "verbatim":
            print(f"  证据通过={check['n_verbatim_ok']}/{check['n_raw']} "
                  f"({pct(check['evidence_pass_rate'])})")
        if check["failed_qids"]:
            print("  失败 qid:", ", ".join(check["failed_qids"]))
        if check["not_checked_qids"]:
            print("  未知 qid:", ", ".join(check["not_checked_qids"]))
    if checks:
        print("  以上为程序检查，不表示科学结论已经获得证据支持。")

    a = summary["abstention"]
    print(f"\n[拒答] 准确率={pct(a['accuracy'])}  n={a['n']}  "
          f"tp={a['tp']} fp={a['fp']} tn={a['tn']} fn={a['fn']}")

    print("\n[结构化字段]")
    for col, s in summary["fields"].items():
        print(f"  {col}: n={s['n']}  exact={pct(s['exact_match_rate'])}  "
              f"P={num(s['precision'])}  R={num(s['recall'])}  F1={num(s['f1'])}")

    print("\n[answer_status 分布]", summary["answer_status"])


def main() -> int:
    parser = argparse.ArgumentParser(description="文献问答评测")
    parser.add_argument("--gold", type=Path, default=DEFAULT_GOLD)
    parser.add_argument("--outputs", type=Path, default=DEFAULT_OUTPUTS)
    parser.add_argument("--corpus", type=Path, default=DEFAULT_CORPUS)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--split", choices=["dev", "test"], default=None,
                        help="只评测 dev/test 子集（读 data/gold_set/split_v1.csv）")
    args = parser.parse_args()

    gold_rows = [r for r in load_gold(args.gold) if r.get("status") == "verified"]
    if args.split:
        split_csv = ROOT / "data/gold_set/split_v1.csv"
        if not split_csv.exists():
            raise SystemExit(f"拆分文件不存在：{split_csv}（先检查固定划分文件；生成工具为 scripts/maintenance/make_split.py）")
        with open(split_csv, encoding="utf-8-sig") as f:
            allowed = {r["qid"] for r in csv.DictReader(f) if r["split"] == args.split}
        gold_rows = [r for r in gold_rows if r["qid"] in allowed]
    if not gold_rows:
        print("没有符合条件（status=verified 且匹配 split）的 gold 行。")
        print("请检查 --gold 指定的题表、标注状态和 split 划分；字段说明见 data/gold_set/README.md。")
        return 0

    outputs = load_outputs(args.outputs)
    if not outputs:
        print(f"找到 {len(gold_rows)} 条 verified gold，但没有系统输出文件：{args.outputs}")
        print("请先生成系统输出（JSONL，字段契约见本脚本开头说明）。")
        return 0

    result = evaluate(gold_rows, outputs, load_corpus_pmids(args.corpus))
    print_report(result["summary"])

    args.report.parent.mkdir(parents=True, exist_ok=True)
    with open(args.report, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"\n明细已写入 {args.report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
