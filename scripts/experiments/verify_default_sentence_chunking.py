"""Verify runtime defaults against the frozen sentence-512 dev experiment, offline."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

if __package__:
    from .dev_data import ROOT, digest, read_dev
else:
    from dev_data import ROOT, digest, read_dev
from src import pipeline as module
from src.evaluation.metrics import retrieval_metrics, split_list
from src.retrieval.query_expansion import expand_query
from src.service import create_pipeline


def save(path, value):
    with path.open("x", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", required=True, type=Path)
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=False)
    reference_dir = ROOT / "data/eval/chunking_size_512_dev_20261204_v1"
    reference = json.loads((reference_dir / "report.json").read_text(encoding="utf-8"))
    plan = json.loads((reference_dir / "plan.json").read_text(encoding="utf-8"))
    rows = read_dev()
    selected_hash = hashlib.sha256(json.dumps(rows, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    assert selected_hash == plan["selected_dev_sha256"]
    assert len(rows) == 40 and all(row["status"] == "verified" for row in rows)
    for path in ("data/raw/pubmed_articles.json", "data/gold_set/split_v1.csv"):
        assert digest(ROOT / path) == plan["source_sha256"][path], path
    files = ["scripts/experiments/verify_default_sentence_chunking.py", "scripts/experiments/dev_data.py",
             "src/pipeline.py", "src/service.py", "src/retrieval/chunking_experiment.py",
             "src/retrieval/text_boundaries.py", "src/retrieval/bm25.py", "src/retrieval/hybrid.py",
             "src/retrieval/query_expansion.py", "src/evaluation/metrics.py",
             "data/raw/pubmed_articles.json", "data/gold_set/split_v1.csv",
             str((reference_dir / "report.json").relative_to(ROOT)),
             str((reference_dir / "plan.json").relative_to(ROOT))]
    hashes = {path: digest(ROOT / path) for path in files}
    save(args.out_dir / "plan.json", {
        "started_utc": datetime.now(timezone.utc).isoformat(), "source_sha256": hashes,
        "selected_dev_sha256": selected_hash, "scope": "40 English dev questions; no API or sealed test",
        "expected_default": {"chunking_strategy": "sentence", "chunk_limit": 512, "chunk_overlap": 64},
        "checks": ["58 chunks identical to frozen experiment", "real token IDs untruncated",
                   "complete source coverage", "all 40 full dense/hybrid rankings identical",
                   "all document scores within 1e-5", "full abstracts in actual prompt builder"],
    })

    def forbidden(*args, **kwargs):
        raise AssertionError("API calls forbidden in offline verification")

    module.call_llm = forbidden
    # Leave chunking, ranking and expansion settings at their defaults.
    pipe = create_pipeline(api_key="offline-only", local_files_only=True)
    config = pipe.retrieval_config
    assert (config["chunking_strategy"], config["chunk_limit"], config["chunk_overlap"]) == ("sentence", 512, 64)
    assert (config["k"], config["alpha"], config["alias_expansion"], config["retrieval_mode"]) == (5, .6, False, "hybrid")
    assert (config["document_count"], config["chunk_count"], config["split_document_count"]) == (50, 58, 6)
    strategy = "sentence_512_upto64"
    assert pipe.chunks == reference["chunks"][strategy]
    articles = {str(article["pmid"]): article for article in pipe.articles}
    ids = list(articles)
    for pmid, article in articles.items():
        end = 0
        for chunk in (c for c in pipe.chunks if c["pmid"] == pmid):
            assert chunk["start_char"] <= end
            end = max(end, chunk["end_char"])
            assert chunk["text"] == article["title"] + " " + article["abstract"][chunk["start_char"]:chunk["end_char"]]
            token_ids = pipe.model.tokenizer(chunk["text"], truncation=False)["input_ids"]
            actual_ids = pipe.model.tokenize([chunk["text"]])["input_ids"][0].tolist()
            assert actual_ids == token_ids and len(token_ids) == chunk["token_count"] <= 512
        assert end == len(article["abstract"])

    expected = {(r["qid"], r["language"]): r for r in reference["records"]}
    records, differences = [], []
    max_error = {key: 0.0 for key in ("dense", "bm25", "hybrid")}
    for row in rows:
        for language, query in (("original_english", row["question_en"]),):
            ref = expected[row["qid"], language]
            gold = split_list(row["gold_pmids"]) if row["should_abstain"] != "1" else []
            assert expand_query(query) == ref["query"] and gold == ref["gold_pmids"]
            found = pipe.retrieve(query, k=len(ids))
            found_map = {str(a["pmid"]): a for a in found}
            assert set(found_map) == set(ids) and len(found) == len(ids)
            rankings = {
                "hybrid": [str(a["pmid"]) for a in found],
                "dense": sorted(ids, key=lambda p: -found_map[p]["dense_score"]),
            }
            target = ref["strategies"][strategy]
            for branch, ranking in rankings.items():
                if ranking != target["branches"][branch]["ranking"]:
                    differences.append({"qid": row["qid"], "language": language, "branch": branch})
            for pmid, article in found_map.items():
                for name, field in (("dense", "dense_score"), ("bm25", "bm25_score"), ("hybrid", "fused_score")):
                    error = abs(article[field] - target["scores"][pmid][name])
                    max_error[name] = max(error, max_error[name])
                    assert error <= 1e-5, (row["qid"], language, pmid, name, error)
                assert article["best_chunk"]["chunk_id"] == target["scores"][pmid]["best_chunk"]
                assert article["abstract"] == articles[pmid]["abstract"]
            # The default-k path, service data and generator must keep whole documents.
            top = pipe.retrieve(query)
            assert [str(a["pmid"]) for a in top] == rankings["hybrid"][:5]
            assert len(top) == len({str(a["pmid"]) for a in top}) == 5
            prompt = module.build_structured_prompt(row["question_en"], top)
            assert all(f"[PMID: {a['pmid']}] {a['title']}\n{a['abstract']}" in prompt for a in top)
            records.append({"qid": row["qid"], "language": language, "query": expand_query(query),
                            "gold_pmids": gold, "rankings": rankings,
                            "metrics_at_5": retrieval_metrics(gold, rankings["hybrid"][:5]) if gold else None,
                            "prompt_preserves_full_abstracts": True,
                            "top5": [{k: a[k] for k in ("pmid", "dense_score", "bm25_score", "fused_score", "best_chunk")} for a in top]})
        if len(records) % 20 == 0:
            print(f"Verified {len(records)}/40 queries", flush=True)
    summary = {}
    for language in ("original_english",):
        selected = [r for r in records if r["language"] == language and r["metrics_at_5"] is not None]
        assert len(selected) == 35
        summary[language] = {"n_scored": len(selected), "n_hit": sum(r["metrics_at_5"]["hit"] for r in selected),
            **{key: sum(r["metrics_at_5"][key] for r in selected) / len(selected) for key in ("hit", "recall", "mrr")}}
    report = {"source_sha256": hashes, "config": config, "summary": summary,
              "checks": {"identical_chunks": len(pipe.chunks), "max_input_tokens": max(c["token_count"] for c in pipe.chunks),
                         "ranking_comparisons": len(records) * 2, "ranking_differences": differences,
                         "max_score_error": max_error, "full_prompt_checks": len(records), "api_calls": 0},
              "records": records, "passed": not differences}
    assert hashes == {path: digest(ROOT / path) for path in files}
    save(args.out_dir / "report.json", report)
    print(json.dumps({"config": config, "summary": summary, "checks": report["checks"]}, ensure_ascii=False, indent=2))
    assert not differences, "Runtime ranking differs from frozen sentence-512 experiment; inspect report"


if __name__ == "__main__":
    main()
