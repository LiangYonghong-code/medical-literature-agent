"""Compare drug-alias expansion methods on English dev questions.

Evaluate appended aliases and separate queries, then check the opt-in runtime path.
Uses the local model without generation API calls.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

if __package__:
    from .dev_data import ROOT, read_dev, digest
else:
    from dev_data import ROOT, read_dev, digest
from src.pipeline import LiteratureQAPipeline
from src.retrieval.query_expansion import expand_drug_aliases, expand_query, drug_query_variants
from src.retrieval.hybrid import fuse_scores, top_k
from src.evaluation.metrics import retrieval_metrics, split_list


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    questions = read_dev()
    assert len(questions) == 40 and all(r["status"] == "verified" for r in questions)
    # Keep the original alias experiment's unchunked baseline reproducible.
    pipe = LiteratureQAPipeline(api_key="offline-only", local_files_only=True,
                                alias_expansion=True, chunking_strategy="none")
    cache = {}
    def retrieve_all(query):
        if query not in cache:
            cache[query] = pipe.retrieve(query, k=len(pipe.articles), expand=False)
        return cache[query]
    records = []
    for row in questions:
        qid = row["qid"]
        for language, query in (("original_english", row["question_en"]),):
            baseline = expand_query(query)
            expanded = expand_drug_aliases(baseline)
            all_docs = retrieve_all(baseline)
            old_top = [str(a["pmid"]) for a in all_docs[:5]]

            by_id = {str(a["pmid"]): a for a in all_docs}
            dense = [by_id[str(a["pmid"])]["dense_score"] for a in pipe.articles]
            scores = fuse_scores(dense, pipe.bm25.get_scores(expanded), pipe.alpha)
            variants = {
                "baseline": old_top,
                "both_branches": [str(a["pmid"]) for a in retrieve_all(expanded)[:5]],
                "bm25_only": [str(pipe.articles[i]["pmid"]) for i in top_k(scores, 5)],
            }
            variant_queries = list(dict.fromkeys(expand_query(q) for q in drug_query_variants(query)))
            variant_docs = [retrieve_all(q) for q in variant_queries]
            variant_maps = [{str(a["pmid"]): a for a in docs} for docs in variant_docs]
            ranks = [{str(a["pmid"]): rank for rank, a in enumerate(docs, 1)} for docs in variant_docs]
            max_scores = [max(m[str(a["pmid"])]["fused_score"] for m in variant_maps) for a in pipe.articles]
            rrf_scores = [sum(1 / (60 + r[str(a["pmid"])]) for r in ranks) for a in pipe.articles]
            variants["multiquery_max"] = [str(pipe.articles[i]["pmid"]) for i in top_k(max_scores, 5)]
            variants["multiquery_rrf"] = [str(pipe.articles[i]["pmid"]) for i in top_k(rrf_scores, 5)]
            # Preserve a strong match to either equivalent spelling. Compare
            # within-query ranks, not absolute scores from different queries.
            best_order = sorted(range(len(pipe.articles)), key=lambda i: (
                min(r[str(pipe.articles[i]["pmid"])] for r in ranks),
                sum(r[str(pipe.articles[i]["pmid"])] for r in ranks), str(pipe.articles[i]["pmid"])))
            variants["multiquery_best_rank"] = [str(pipe.articles[i]["pmid"]) for i in best_order[:5]]
            actual = pipe.retrieve(query)
            assert [str(a["pmid"]) for a in actual] == variants["multiquery_best_rank"], (qid, language)
            gold = split_list(row["gold_pmids"]) if row["should_abstain"] != "1" else []
            records.append({"qid": qid, "language": language, "query": query,
                            "baseline_query": baseline, "expanded_query": expanded,
                            "variant_queries": variant_queries,
                            "variant_rankings": [[str(a["pmid"]) for a in docs] for docs in variant_docs],
                            "runtime_verified": True,
                            "gold_pmids": gold, "scored": bool(gold),
                            "variants": {name: {"pmids": pmids,
                                "metrics": retrieval_metrics(gold, pmids) if gold else None,
                                "gold_hit": [p for p in gold if p in pmids],
                                "gold_lost_vs_baseline": [p for p in gold if p in old_top and p not in pmids],
                                "gold_gained_vs_baseline": [p for p in gold if p not in old_top and p in pmids],
                            } for name, pmids in variants.items()}})
        if len(records) % 20 == 0:
            print(f"Reviewed {len(records)}/40 English dev questions", flush=True)
    summary = {}
    for language in ("original_english",):
        scored = [r for r in records if r["language"] == language and r["scored"]]
        assert len(scored) == 35
        summary[language] = {}
        for name in ("baseline", "both_branches", "bm25_only", "multiquery_max", "multiquery_rrf", "multiquery_best_rank"):
            metrics = [r["variants"][name]["metrics"] for r in scored]
            summary[language][name] = {
                "n": len(metrics), "hit_count": sum(m["hit"] for m in metrics),
                "mean_recall": sum(m["recall"] for m in metrics) / len(metrics),
                "mrr": sum(m["mrr"] for m in metrics) / len(metrics),
                "gold_lost_qids": [r["qid"] for r in scored if r["variants"][name]["gold_lost_vs_baseline"]],
                "gold_gained_qids": [r["qid"] for r in scored if r["variants"][name]["gold_gained_vs_baseline"]],
            }
    paths = ["src/retrieval/query_expansion.py", "src/pipeline.py", "src/retrieval/bm25.py",
             "src/retrieval/hybrid.py", "scripts/experiments/compare_drug_aliases.py",
             "data/raw/pubmed_articles.json", "data/gold_set/split_v1.csv",
]
    report = {"scope": "40 English dev questions, 35 answerable; no API or test",
              "config": {"k": 5, "alpha": pipe.alpha, "retrieval_mode": pipe.retrieval_mode,
                         "alias_expansion": True, "default_alias_expansion": False,
                         "merge": "best rank, rank sum, PMID"},
              "source_sha256": {p: digest(ROOT / p) for p in paths},
              "summary": summary, "records": records}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("x", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
