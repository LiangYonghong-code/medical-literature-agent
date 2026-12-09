"""Test whether facts longer than the overlap fit within a single chunk.

Long synthetic facts expose boundary errors that short facts may hide within the
overlap. This follow-up keeps the splitter unchanged and writes a separate report;
it tests chunk integrity, not clinical accuracy or retrieval performance.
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
    files = ["scripts/experiments/validate_chunking_long_facts.py", "scripts/experiments/validate_chunking_stability.py",
             "src/retrieval/chunking_experiment.py", "src/retrieval/text_boundaries.py"]
    hashes = {p: digest(ROOT / p) for p in files}
    shifts = list(range(0, 80, 4)) + [120, 240]
    save(args.out_dir / "plan.json", {
        "started_utc": datetime.now(timezone.utc).isoformat(), "source_sha256": hashes,
        "fixed_rule": {"strategy": "sentence", "model_limit": 512, "chunk_limit": 384, "overlap": 64},
        "reason_for_followup": "Short facts in v1 are shorter than overlap; stronger boundary tests are needed.",
        "synthetic_shifts_in_filler_sentences": shifts,
        "total_filler_sentences": 300,
        "families": ["long_plain", "long_abbreviation", "long_hard_wrap", "long_lowercase", "long_cross_sentence"],
        "gates": ["source integrity", "each single-sentence fact of >64 and <=384 tokens including title fits some chunk"],
        "scope": "authored synthetic stress fixtures; not medical evidence or generalization accuracy",
        "decision": "record all outcomes; do not alter splitter or tune sizes; no test/API/runtime changes"})
    model = SentenceTransformer("BAAI/bge-small-en-v1.5", local_files_only=True)
    tokenizer = model.tokenizer
    count = lambda text: len(tokenizer(text, truncation=False)["input_ids"])
    filler = "Background information is recorded for this synthetic validation example. "
    # A single long sentence with no internal sentence boundary.
    before = (
        "In this synthetic example, the comparison was restricted to adults who met the eligibility criteria, "
        "had completed baseline measurements before allocation, had no recorded exposure to the excluded interventions, "
        "received the same observation schedule in both groups, and were assessed with the prespecified measurement procedure, "
        "while the protocol required the same handling of missing observations, the same definition of the endpoint, "
        "the same observation period and the same rules for identifying a change from baseline, "
        "and the investigator "
    )
    after = (
        "recorded that compound ALPHA at 10 mg did not improve endpoint X compared with control after 24 hours, "
        "with this statement applying only to the specified population, intervention, comparator and observation period, "
        "without supporting an inference about a different population, a higher dose, repeated administration, "
        "a different endpoint, an alternative comparator or a longer follow-up period in this wholly invented fixture."
    )
    plain = before + after
    templates = {
        "long_plain": plain,
        "long_abbreviation": before.replace("the investigator ", "Dr. Smith ") + after,
        "long_hard_wrap": plain,
        "long_lowercase": plain[0].lower() + plain[1:],
        "long_cross_sentence": before.removesuffix("and the investigator ") + "the eligibility restriction applied. "
            + "The investigator " + after,
    }
    fixtures = []
    for family, fact in templates.items():
        assert 64 < count("Synthetic " + fact) <= 384
        for shift in shifts:
            # All variants use the same minimum document length, independent of outcome.
            raw = filler * shift + fact + " " + filler * max(0, 300 - shift)
            assert count("Synthetic " + raw) >= 3000
            text = reformat(raw, "wrap40") if family == "long_hard_wrap" else raw
            start, end = find_span(text, fact)
            fixtures.append({"id": f"{family}-{shift}", "family": family,
                "article": {"pmid": f"synthetic-{family}-{shift}", "title": "Synthetic", "abstract": text},
                "expected_rejection": False,
                "probes": [{"label": "authored_long_fact", "start_char": start, "end_char": end,
                            "scope": "cross_sentence" if family == "long_cross_sentence" else "single_sentence",
                            "tokens_with_title": count("Synthetic " + text[start:end])}]})
    save(args.out_dir / "fixtures.json", fixtures)
    records = []
    for i, fixture in enumerate(fixtures):
        records.append(check_fixture(fixture, tokenizer, model))
        if (i + 1) % 22 == 0:
            print(f"Checked {i+1}/{len(fixtures)} long-fact fixtures", flush=True)
    summary = {}
    for family in templates:
        selected = [r for r in records if r["family"] == family]
        probes = [p for r in selected for p in r.get("probes", [])]
        summary[family] = {"cases": len(selected), "integrity_pass": sum(r["integrity_pass"] for r in selected),
            "probe_count": len(probes), "incomplete_probes": sum(not p["complete_in_one_chunk"] for p in probes),
            "affected_cases": [r["id"] for r in selected if any(not p["complete_in_one_chunk"] for p in r.get("probes", []))]}
    failures = [r["id"] for r in records if any(p["scope"] == "single_sentence" and not p["complete_in_one_chunk"] for p in r.get("probes", []))]
    assert {p: digest(ROOT / p) for p in files} == hashes
    save(args.out_dir / "report.json", {"source_sha256": hashes, "fixtures_sha256": digest(args.out_dir / "fixtures.json"),
        "summary": summary, "records": records, "integrity_gate_pass": all(r["integrity_pass"] for r in records),
        "authored_single_sentence_gate_pass": not failures, "failed_single_sentence_cases": failures,
        "retrieval_generalization": "not evaluated"})
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
