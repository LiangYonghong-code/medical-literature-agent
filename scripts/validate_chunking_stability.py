"""Frozen-rule robustness probes, NOT an independent medical retrieval benchmark.

Uses a cached real BGE tokenizer/model input preparation, synthetic fixtures and
format-only variants of the existing corpus. Never reads sealed test questions,
calls an API, tunes a splitter, or generates answers. All failures are retained.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import textwrap
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"
from sentence_transformers import SentenceTransformer
from src.retrieval.chunking_experiment import chunk_article


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    with path.open("x", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write("\n")


def reformat(text, mode):
    if mode == "original":
        return text
    flat = " ".join(text.split())
    if mode == "flat":
        return flat
    return textwrap.fill(flat, width=int(mode[4:]), break_long_words=False,
                         break_on_hyphens=False)


def find_span(text, phrase):
    pattern = r"\s+".join(re.escape(word) for word in phrase.split())
    match = re.search(pattern, text)
    if not match:
        raise ValueError("Fixture phrase is absent after whitespace transformation")
    return match.start(), match.end()


def build_fixtures(tokenizer, corpus, previous):
    count = lambda text: len(tokenizer(text, truncation=False)["input_ids"])
    fixtures = []
    # Exact token lengths straddle both the candidate chunk budget and model limit.
    for size in (128, 383, 384, 385, 511, 512, 513, 1024, 3000, 6000):
        text = "word " * (size - count("Synthetic "))
        assert count("Synthetic " + text) == size
        fixtures.append({"id": f"length-{size}", "family": "exact_length",
                         "article": {"pmid": f"synthetic-length-{size}", "title": "Synthetic", "abstract": text},
                         "expected_rejection": False, "probes": []})
    filler = "Background information is recorded for this synthetic validation example. "
    templates = {
        "plain_sentence": "In this synthetic example, compound ALPHA did not improve endpoint X at 10 mg compared with control after 24 hours.",
        "abbreviation": "Dr. Smith recorded that compound ALPHA did not improve endpoint X at 10 mg compared with control after 24 hours.",
        "decimal_unicode": "In this synthetic example, ALPHA at 0.29 mg/kg did not improve β activity compared with 0.94 mg/kg after 24 hours.",
        "hard_wrap": "In this synthetic example, compound ALPHA did not improve endpoint X at 10 mg compared with control after 24 hours.",
        "lowercase_start": "in this synthetic example, compound ALPHA did not improve endpoint X at 10 mg compared with control after 24 hours.",
        "cross_sentence_context": "Only adults were included in this synthetic example. No improvement was recorded for compound ALPHA at 10 mg after 24 hours.",
    }
    # The shift grid is declared before any output is scored. No QID-based rules.
    shifts = list(range(0, 40, 2)) + [120, 240]
    for family, fact in templates.items():
        for shift in shifts:
            raw = filler * shift + fact + " "
            while count("Synthetic " + raw) < 3000:
                raw += filler
            text = reformat(raw, "wrap40") if family == "hard_wrap" else raw
            start, end = find_span(text, fact)
            fixtures.append({"id": f"{family}-{shift}", "family": family,
                "article": {"pmid": f"synthetic-{family}-{shift}", "title": "Synthetic", "abstract": text},
                "expected_rejection": False,
                "probes": [{"label": "authored_synthetic_fact", "start_char": start, "end_char": end,
                            "scope": "cross_sentence" if family == "cross_sentence_context" else "single_sentence"}]})
    for name, title, abstract, reject in (
        ("empty", "Synthetic", "", False),
        ("only_whitespace", "Synthetic", " \n\t " * 1000, False),
        ("trailing_whitespace", "Synthetic", filler * 100 + " \n\t " * 1000, False),
        ("oversized_title", "word " * 400, filler * 100, True),
        ("title_overlap_conflict", "word " * 330, filler * 100, True),
        ("giant_sentence", "Synthetic", "unbroken " * 3000, False),
    ):
        fixtures.append({"id": name, "family": "boundary_input",
                         "article": {"pmid": f"synthetic-{name}", "title": title, "abstract": abstract},
                         "expected_rejection": reject, "probes": []})
    grouped = defaultdict(list)
    for piece in previous["gold_piece_visibility"]:
        grouped[piece["pmid"]].append(piece)
    for article in corpus:
        for mode in ("original", "flat", "wrap80", "wrap40"):
            text = reformat(article["abstract"], mode)
            assert text.split() == article["abstract"].split()
            probes = []
            for piece in grouped[str(article["pmid"])]:
                start, end = find_span(text, piece["piece"])
                probes.append({"label": f"{piece['qid']}:{piece['pmid']}",
                               "start_char": start, "end_char": end, "scope": "existing_dev_quote"})
            fixtures.append({"id": f"corpus-{article['pmid']}-{mode}", "family": f"corpus_{mode}",
                             "article": dict(article, abstract=text), "probes": probes,
                             "expected_rejection": False})
    return fixtures


def check_fixture(fixture, tokenizer, model):
    article = fixture["article"]
    text = article["abstract"]
    full = article["title"] + " " + text
    result = {"id": fixture["id"], "family": fixture["family"],
              "full_tokens": len(tokenizer(full, truncation=False)["input_ids"]),
              "expected_rejection": fixture["expected_rejection"]}
    started = time.perf_counter()
    try:
        chunks = chunk_article(article, tokenizer, strategy="sentence")
    except Exception as error:
        result.update(error_type=type(error).__name__, error=str(error),
                      integrity_pass=fixture["expected_rejection"] and isinstance(error, ValueError))
        result["seconds"] = time.perf_counter() - started
        return result
    checks = {"not_expected_rejection": not fixture["expected_rejection"],
              "deterministic": chunks == chunk_article(article, tokenizer, strategy="sentence"),
              "unique_ids": len({c["chunk_id"] for c in chunks}) == len(chunks),
              "exact_source": True, "bounded_untruncated_inputs": True,
              "coverage": True, "ordered_progress": True,
              "short_document_unchanged": result["full_tokens"] > 512 or
                  (len(chunks) == 1 and chunks[0]["text"] == full and chunks[0]["boundary"] == "unchanged")}
    covered, prior_start = 0, -1
    for c in chunks:
        start, end = c["start_char"], c["end_char"]
        checks["exact_source"] &= c["text"] == article["title"] + " " + text[start:end] and c["pmid"] == str(article["pmid"])
        checks["coverage"] &= 0 <= start <= covered and start <= end <= len(text)
        checks["ordered_progress"] &= start > prior_start
        prior_start, covered = start, max(covered, end)
        expected = tokenizer(c["text"], truncation=False)["input_ids"]
        actual = model.tokenize([c["text"]])["input_ids"][0].tolist()
        limit = 512 if c["boundary"] == "unchanged" else 384
        checks["bounded_untruncated_inputs"] &= actual == expected and len(expected) == c["token_count"] <= limit
    checks["coverage"] &= covered == len(text)
    probes = []
    for p in fixture["probes"]:
        matches = [c["chunk_id"] for c in chunks if c["start_char"] <= p["start_char"] and p["end_char"] <= c["end_char"]]
        probes.append(dict(p, complete_in_one_chunk=matches,
                           phrase=text[p["start_char"]:p["end_char"]]))
    result.update(checks=checks, integrity_pass=all(checks.values()), chunks=chunks,
                  probes=probes, seconds=time.perf_counter() - started)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=False)
    sources = ["src/retrieval/chunking_experiment.py", "scripts/validate_chunking_stability.py",
               "src/retrieval/text_boundaries.py",
               "data/raw/pubmed_articles.json", "data/eval/chunking_dev_20261204_v1/report.json"]
    hashes = {p: digest(ROOT / p) for p in sources}
    save(args.out_dir / "plan.json", {
        "started_utc": datetime.now(timezone.utc).isoformat(), "source_sha256": hashes,
        "fixed_rule": {"strategy": "sentence", "model_limit": 512, "chunk_limit": 384, "overlap": 64},
        "design": {"lengths": [128, 383, 384, 385, 511, 512, 513, 1024, 3000, 6000],
                   "synthetic_shifts_in_filler_sentences": list(range(0, 40, 2)) + [120, 240],
                   "formats": ["original", "flat", "wrap80", "wrap40"]},
        "gates": ["source coverage", "bounded actual model input", "determinism", "PMID preservation",
                  "no split of authored single-sentence facts that fit the budget"],
        "scope": "engineering and formatting robustness only; synthetic facts are not medical evidence",
        "excluded": ["sealed test questions", "new medical gold", "API", "reranking", "parameter tuning", "production changes"],
        "decision": "retain all failures; no claim of retrieval generalization from these probes"})
    model = SentenceTransformer("BAAI/bge-small-en-v1.5", local_files_only=True)
    assert model.max_seq_length == 512
    tokenizer = model.tokenizer
    corpus = json.loads((ROOT / "data/raw/pubmed_articles.json").read_text(encoding="utf-8"))
    previous = json.loads((ROOT / sources[-1]).read_text(encoding="utf-8"))
    fixtures = build_fixtures(tokenizer, corpus, previous)
    save(args.out_dir / "fixtures.json", fixtures)
    records = []
    for i, fixture in enumerate(fixtures):
        records.append(check_fixture(fixture, tokenizer, model))
        if (i + 1) % 40 == 0:
            print(f"Checked {i + 1}/{len(fixtures)} fixtures", flush=True)
    summary = {}
    for family in sorted({r["family"] for r in records}):
        selected = [r for r in records if r["family"] == family]
        probes = [p for r in selected for p in r.get("probes", [])]
        summary[family] = {"cases": len(selected), "integrity_pass": sum(r["integrity_pass"] for r in selected),
                           "probe_count": len(probes), "incomplete_probes": sum(not p["complete_in_one_chunk"] for p in probes),
                           "affected_cases": [r["id"] for r in selected if any(not p["complete_in_one_chunk"] for p in r.get("probes", []))]}
    failed_atomic = [r["id"] for r in records if any(p["scope"] == "single_sentence" and not p["complete_in_one_chunk"] for p in r.get("probes", []))]
    assert {p: digest(ROOT / p) for p in sources} == hashes
    save(args.out_dir / "report.json", {"source_sha256": hashes, "fixtures_sha256": digest(args.out_dir / "fixtures.json"),
        "summary": summary, "records": records,
        "integrity_gate_pass": all(r["integrity_pass"] for r in records),
        "authored_single_sentence_gate_pass": not failed_atomic,
        "failed_single_sentence_cases": failed_atomic,
        "retrieval_generalization": "not established; no new independent real query/document labels"})
    print(json.dumps({"summary": summary, "integrity_failures": [r["id"] for r in records if not r["integrity_pass"]],
                      "failed_single_sentence_cases": failed_atomic}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
