"""把 gold set 分层抽样拆成 dev / test，冻结成 split_v1.csv。

设计（2026-11-17，本人已确认 40 dev / 20 test）：
- 按 question_type 分层，test 约 1/3；
- 8 道应拒答题按 5 dev / 3 test 拆，保证 test 里也有"该拒答却答了"的题型；
- 固定随机种子，结果可复现；本文件是拆分的唯一来源，改拆分须新开 split_v2。

用法（项目根目录下）：
    python scripts/make_split.py
"""

from __future__ import annotations

import csv
import random
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GOLD_CSV = ROOT / "data/gold_set/questions_v0.csv"
OUT_CSV = ROOT / "data/gold_set/split_v1.csv"

SEED = 42

# 每类题型分到 test 的条数（合计 20）
TEST_N_BY_TYPE = {
    "safety": 7,
    "overdose_management": 4,
    "pregnancy_child": 3,
    "mechanism": 1,
    "pharmacokinetics": 2,
    "efficacy": 1,
    "clinical_use": 2,
}

# 应拒答题归属（8 道 → test 3 道：Q09/Q57/Q59；其余 5 道进 dev）
FORCED_TEST_ABSTAIN = {"Q09", "Q57", "Q59"}
FORCED_DEV_ABSTAIN = {"Q18", "Q26", "Q56", "Q58", "Q60"}

# 已用于结构化输出冒烟验证的题，强制进 dev，避免污染 test
FORCED_DEV_SMOKE = {"Q01", "Q02", "Q03", "Q04", "Q05"}


def main() -> int:
    with open(GOLD_CSV, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    rng = random.Random(SEED)
    test: set[str] = set(FORCED_TEST_ABSTAIN)

    by_type: dict[str, list[str]] = {}
    for r in rows:
        by_type.setdefault(r["question_type"], []).append(r["qid"])

    for qtype, test_n in TEST_N_BY_TYPE.items():
        # 该题型里被强制分进 test 的应拒答题，先从 test_n 里扣掉
        forced_in_type = {
            r["qid"] for r in rows
            if r["question_type"] == qtype and r["qid"] in FORCED_TEST_ABSTAIN
        }
        pick = test_n - len(forced_in_type)
        non_abstain = [
            r["qid"] for r in rows
            if r["question_type"] == qtype and r["should_abstain"] != "1"
            and r["qid"] not in FORCED_DEV_SMOKE
        ]
        rng.shuffle(non_abstain)
        test.update(non_abstain[:pick])

    # 应拒答题兜底：确保 FORCED_DEV_ABSTAIN 不进 test，FORCED_TEST_ABSTAIN 必进
    test -= FORCED_DEV_ABSTAIN
    test |= FORCED_TEST_ABSTAIN
    test -= FORCED_DEV_SMOKE

    all_qids = [r["qid"] for r in rows]
    dev = [q for q in all_qids if q not in test]

    # 自检
    assert set(dev) | test == set(all_qids)
    assert len(test) == 20, f"test={len(test)}"
    assert len(dev) == 40, f"dev={len(dev)}"
    abstain_test = {r["qid"] for r in rows if r["should_abstain"] == "1"} & test
    assert len(abstain_test) == 3, f"test 应拒答题={len(abstain_test)}"

    with open(OUT_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["qid", "question_type", "difficulty", "should_abstain", "split"])
        for r in sorted(rows, key=lambda x: x["qid"]):
            w.writerow([r["qid"], r["question_type"], r["difficulty"],
                        r["should_abstain"], "test" if r["qid"] in test else "dev"])

    print(f"拆分完成，写入 {OUT_CSV.name}")
    print(f"  dev = {len(dev)}   test = {len(test)}")
    print(f"  应拒答题：test {len(abstain_test)} 道，dev {8 - len(abstain_test)} 道")
    print("  test 题型分布:", dict(Counter(
        r["question_type"] for r in rows if r["qid"] in test)))
    print("  test qids:", ", ".join(sorted(test)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
