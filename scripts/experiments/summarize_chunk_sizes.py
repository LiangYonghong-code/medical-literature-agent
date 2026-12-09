"""Verify comparability and summarize the fixed 384/512 dev experiment reports."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data/eval"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    directories = {s: BASE / f"chunking_size_{s}_dev_20261204_v1" for s in (384, 512)}
    reports = {s: read(d / "report.json") for s, d in directories.items()}
    plans = {s: read(d / "plan.json") for s, d in directories.items()}
    assert plans[384]["selected_dev_sha256"] == plans[512]["selected_dev_sha256"]
    assert plans[384]["source_sha256"] == plans[512]["source_sha256"]
    assert {k: v for k, v in plans[384]["fixed"].items() if k != "chunk_limit"} == {
        k: v for k, v in plans[512]["fixed"].items() if k != "chunk_limit"}
    prior = read(BASE / "chunking_dev_current_20261204_v1/report.json")
    assert reports[384]["summary"] == prior["summary"]
    old_equal = 0
    for a, b, old in zip(reports[384]["records"], reports[512]["records"], prior["records"]):
        for key in ("qid", "language", "query", "gold_pmids"):
            assert a[key] == b[key] == old[key]
        assert a["strategies"]["baseline_truncated"] == b["strategies"]["baseline_truncated"]
        for strategy, data in a["strategies"].items():
            for branch in ("dense", "hybrid"):
                assert data["branches"][branch]["ranking"] == old["strategies"][strategy]["branches"][branch]["ranking"]
                old_equal += 1
    size512 = reports[512]["records"]
    equal_top5 = sum(r["strategies"]["token_512_64"]["branches"]["hybrid"]["ranking"][:5] ==
                    r["strategies"]["sentence_512_upto64"]["branches"]["hybrid"]["ranking"][:5] for r in size512)
    equal_full = sum(r["strategies"]["token_512_64"]["branches"]["hybrid"]["ranking"] ==
                    r["strategies"]["sentence_512_upto64"]["branches"]["hybrid"]["ranking"] for r in size512)
    output = {"report_sha256": {str((d / "report.json").relative_to(ROOT)): hashlib.sha256((d / "report.json").read_bytes()).hexdigest()
                               for d in directories.values()},
              "same_queries_gold_sources_and_baseline": True, "only_fixed_setting_changed": "chunk_limit",
              "384_matches_prior_ranking_count": old_equal,
              "512_methods_identical_top5_hybrid_rankings": equal_top5,
              "512_methods_identical_full_hybrid_rankings": equal_full,
              "query_condition_count": len(size512),
              "max_new_chunk_tokens": {str(size): {name: max(c["token_count"] for c in group if c["boundary"] != "unchanged")
                  for name, group in r["chunks"].items() if name != "baseline_truncated"} for size, r in reports.items()},
              "hybrid_top5": [s for r in reports.values() for s in r["summary"] if s["branch"] == "hybrid" and s["k"] == 5]}
    with (BASE / "chunking_size_comparison_20261204_v1.json").open("x", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({k: v for k, v in output.items() if k not in ("report_sha256", "hybrid_top5")}, indent=2))


if __name__ == "__main__":
    main()
