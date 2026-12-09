"""Verify scan optimization preserves all recorded boundaries and dev inputs."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "data/eval"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    old_dir = BASE / "chunking_boundary_fix_20261204_v1"
    new_dir = BASE / "chunking_boundary_fix_20261204_v2"
    old, new = read(old_dir / "report.json"), read(new_dir / "report.json")
    snapshot = BASE / "chunking_rule_snapshots/boundary_fix_before_scan_optimization/text_boundaries.py"
    for path, digest in old["source_sha256"].items():
        source = snapshot if path == "src/retrieval/text_boundaries.py" else ROOT / path
        assert hashlib.sha256(source.read_bytes()).hexdigest() == digest
    for path, digest in new["source_sha256"].items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest
    assert old["fixtures_sha256"] == new["fixtures_sha256"]
    assert old["summary"] == new["summary"]
    assert len(old["records"]) == len(new["records"]) == 563
    for a, b in zip(old["records"], new["records"]):
        assert {k: v for k, v in a.items() if k != "seconds"} == {k: v for k, v in b.items() if k != "seconds"}
    dev = read(BASE / "chunking_dev_boundary_fix_20261204_v1/report.json")
    current = [c for r in new["records"] if r["family"] == "corpus_original" for c in r["chunks"]]
    by_id = lambda rows: sorted(rows, key=lambda c: c["chunk_id"])
    assert by_id(current) == by_id(dev["chunks"]["sentence_384_upto64"])
    baseline = read(BASE / "chunking_dev_20261204_v1/report.json")
    top5_equal, full_equal = 0, 0
    for a, b in zip(baseline["records"], dev["records"]):
        assert (a["qid"], a["language"]) == (b["qid"], b["language"])
        for branch in ("dense", "hybrid"):
            before = a["strategies"]["sentence_384_upto64"]["branches"][branch]["ranking"]
            after = b["strategies"]["sentence_384_upto64"]["branches"][branch]["ranking"]
            top5_equal += before[:5] == after[:5]
            full_equal += before == after
    result = {"identical_fixture_records_except_timing": 563,
              "final_sentence_chunks_equal_dev_run": len(current),
              "dev_top5_rankings_equal_pre_fix": top5_equal,
              "dev_full_rankings_equal_pre_fix": full_equal, "dev_ranking_count": len(dev["records"]) * 2,
              "single_run_validation_seconds_before": sum(r["seconds"] for r in old["records"]),
              "single_run_validation_seconds_after": sum(r["seconds"] for r in new["records"]),
              "timing_scope": "Includes duplicate splitting and tokenizer integrity checks; not query latency or a controlled benchmark."}
    with (new_dir / "equivalence.json").open("x", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
        f.write("\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
