"""Audit frozen-rule robustness results using saved sources and spans, no model/API."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report_dir", type=Path)
    args = parser.parse_args()
    read = lambda name: json.loads((args.report_dir / name).read_text(encoding="utf-8"))
    plan, report, fixtures = read("plan.json"), read("report.json"), read("fixtures.json")
    assert report["source_sha256"] == plan["source_sha256"]
    assert all(sha(ROOT / p) == value for p, value in report["source_sha256"].items())
    assert sha(args.report_dir / "fixtures.json") == report["fixtures_sha256"]
    fixtures = {f["id"]: f for f in fixtures}
    assert len(fixtures) == len(report["records"]) == len({r["id"] for r in report["records"]})
    recomputed, examples, integrity_failed, single_failed = defaultdict(list), [], [], []
    for r in report["records"]:
        fixture = fixtures[r["id"]]
        assert fixture["family"] == r["family"]
        text = fixture["article"]["abstract"]
        recomputed[r["family"]].append(r)
        if not r["integrity_pass"]:
            integrity_failed.append(r["id"])
        if "error" in r:
            assert r["integrity_pass"] == (fixture["expected_rejection"] and r["error_type"] == "ValueError")
            continue
        assert len(r["probes"]) == len(fixture["probes"])
        covered = 0
        for chunk in r["chunks"]:
            assert chunk["text"] == fixture["article"]["title"] + " " + text[chunk["start_char"]:chunk["end_char"]]
            assert chunk["start_char"] <= covered
            covered = max(covered, chunk["end_char"])
        assert covered == len(text)
        for p, original in zip(r["probes"], fixture["probes"]):
            assert all(p[k] == v for k, v in original.items())
            assert p["phrase"] == text[p["start_char"]:p["end_char"]]
            matches = [c["chunk_id"] for c in r["chunks"] if c["start_char"] <= p["start_char"] and p["end_char"] <= c["end_char"]]
            assert matches == p["complete_in_one_chunk"]
            if not matches:
                if p["scope"] == "single_sentence":
                    single_failed.append(r["id"])
                examples.append({"id": r["id"], "family": r["family"], "probe": p,
                    "intersecting_chunks": [{k: c[k] for k in ("chunk_id", "start_char", "end_char", "boundary")}
                        for c in r["chunks"] if c["start_char"] < p["end_char"] and p["start_char"] < c["end_char"]]})
    for family, records in recomputed.items():
        probes = [p for r in records for p in r.get("probes", [])]
        assert report["summary"][family] == {
            "cases": len(records), "integrity_pass": sum(r["integrity_pass"] for r in records),
            "probe_count": len(probes), "incomplete_probes": sum(not p["complete_in_one_chunk"] for p in probes),
            "affected_cases": [r["id"] for r in records if any(not p["complete_in_one_chunk"] for p in r.get("probes", []))]}
    assert report["integrity_gate_pass"] == (not integrity_failed)
    assert report["failed_single_sentence_cases"] == single_failed
    assert report["authored_single_sentence_gate_pass"] == (not single_failed)
    result = {"hashes_match": True, "case_count": len(fixtures), "summary_groups_recomputed": len(recomputed),
              "integrity_failed_cases": integrity_failed, "single_sentence_failed_cases": single_failed,
              "incomplete_probe_examples": examples,
              "limits": "Recomputes spans and counts; does not independently rerun tokenizer or measure retrieval accuracy."}
    with (args.report_dir / "audit.json").open("x", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({k: v for k, v in result.items() if k != "incomplete_probe_examples"}, indent=2))


if __name__ == "__main__":
    main()
