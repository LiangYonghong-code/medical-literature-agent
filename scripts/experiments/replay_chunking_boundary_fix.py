"""Replay saved stability fixtures and additional synthetic boundary cases.

Uses fixed splitter parameters. The results measure boundary handling on these
fixtures, not generalization to new medical evidence.
"""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path

if __package__:
    from .validate_chunking_stability import ROOT, SentenceTransformer, check_fixture, digest, find_span, reformat, save
else:
    from validate_chunking_stability import ROOT, SentenceTransformer, check_fixture, digest, find_span, reformat, save


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=False)
    inputs = ["data/eval/chunking_stability_20261204_v1/fixtures.json",
              "data/eval/chunking_stability_long_facts_20261204_v2/fixtures.json"]
    files = ["scripts/experiments/replay_chunking_boundary_fix.py", "scripts/experiments/validate_chunking_stability.py",
             "src/retrieval/chunking_experiment.py", "src/retrieval/text_boundaries.py", *inputs]
    hashes = {p: digest(ROOT / p) for p in files}
    shifts = [3, 11, 19, 37, 71, 133, 251]
    replacements = {"title_initial": "Prof. K. Jones", "reference": "the reviewer of Fig. S2",
                    "initial_chain": "J. R. Smith", "clarification": "the observer, i.e. the investigator,",
                    "citation": "the investigator cited by Jones et al."}
    save(args.out_dir / "plan.json", {"started_utc": datetime.now(timezone.utc).isoformat(),
        "source_sha256": hashes, "fixed_rule": {"strategy": "sentence", "model_limit": 512, "chunk_limit": 384, "overlap": 64},
        "replay_count": 458, "new_cases": {"replacements": replacements, "shifts": shifts,
        "formats": ["flat", "wrap53", "crlf53"], "count": 105},
        "decision": "retain failures; do not tune chunk sizes or enable production; cross-sentence risks reported separately"})
    fixtures = [f for path in inputs for f in json.loads((ROOT / path).read_text(encoding="utf-8"))]
    base = next(f for f in fixtures if f["id"] == "long_plain-24")
    p = base["probes"][0]
    fact = base["article"]["abstract"][p["start_char"]:p["end_char"]]
    filler = "Background information is recorded for this synthetic validation example. "
    for kind, replacement in replacements.items():
        changed = fact.replace("the investigator", replacement)
        assert changed != fact
        for shift in shifts:
            raw = filler * shift + changed + " " + filler * (300 - shift)
            for mode in ("flat", "wrap53", "crlf53"):
                text = reformat(raw, "wrap53" if mode == "crlf53" else mode)
                if mode == "crlf53":
                    text = text.replace("\n", "\r\n")
                start, end = find_span(text, changed)
                identity = f"new-{kind}-{shift}-{mode}"
                fixtures.append({"id": identity, "family": f"new_{kind}_{mode}",
                    "article": {"pmid": f"synthetic-{identity}", "title": "Synthetic", "abstract": text},
                    "expected_rejection": False,
                    "probes": [{"label": "new_synthetic_fact", "start_char": start, "end_char": end, "scope": "single_sentence"}]})
    assert len(fixtures) == len({f["id"] for f in fixtures}) == 563
    save(args.out_dir / "fixtures.json", fixtures)
    model = SentenceTransformer("BAAI/bge-small-en-v1.5", local_files_only=True)
    tokenizer = model.tokenizer
    records = []
    for i, fixture in enumerate(fixtures):
        if fixture["id"].startswith("new-"):
            a, p = fixture["article"], fixture["probes"][0]
            assert 64 < len(tokenizer(a["title"] + " " + a["abstract"][p["start_char"]:p["end_char"]], truncation=False)["input_ids"]) <= 384
        records.append(check_fixture(fixture, tokenizer, model))
        if (i+1) % 100 == 0:
            print(f"Validated {i+1}/{len(fixtures)} cases", flush=True)
    summary = {}
    for family in sorted({r["family"] for r in records}):
        selected = [r for r in records if r["family"] == family]
        probes = [p for r in selected for p in r.get("probes", [])]
        summary[family] = {"cases": len(selected), "integrity_pass": sum(r["integrity_pass"] for r in selected),
            "probe_count": len(probes), "incomplete_probes": sum(not p["complete_in_one_chunk"] for p in probes),
            "affected_cases": [r["id"] for r in selected if any(not p["complete_in_one_chunk"] for p in r.get("probes", []))]}
    failed_atomic = [r["id"] for r in records if any(p["scope"] == "single_sentence" and not p["complete_in_one_chunk"] for p in r.get("probes", []))]
    assert {p: digest(ROOT / p) for p in files} == hashes
    report = {"source_sha256": hashes, "fixtures_sha256": digest(args.out_dir / "fixtures.json"),
              "summary": summary, "records": records,
              "integrity_gate_pass": all(r["integrity_pass"] for r in records),
              "authored_single_sentence_gate_pass": not failed_atomic,
              "failed_single_sentence_cases": failed_atomic, "retrieval_generalization": "not established"}
    save(args.out_dir / "report.json", report)
    print(json.dumps({"cases": len(records), "integrity_pass": report["integrity_gate_pass"],
                      "single_sentence_pass": report["authored_single_sentence_gate_pass"],
                      "incomplete": {k: v for k, v in summary.items() if v["incomplete_probes"]}}, indent=2))


if __name__ == "__main__":
    main()
