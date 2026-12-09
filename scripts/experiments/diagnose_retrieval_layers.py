"""Diagnose data visibility, retrieval and ranking on the dev set.

Uses cached embeddings without answer generation. Gold labels are used for
scoring and visibility checks, not to change the retrieval configuration.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re

if __package__:
    from .dev_data import ROOT, read_dev, digest
else:
    from dev_data import ROOT, read_dev, digest
import numpy as np
from src import pipeline as module
from src.evaluation.metrics import retrieval_metrics, split_list
from src.retrieval.hybrid import top_k, minmax
from src.retrieval.query_expansion import expand_query, drug_query_variants


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    def forbidden(*args, **kwargs):
        raise AssertionError("This diagnosis must not call an API")
    module.call_llm = forbidden
    gold = read_dev()
    assert len(gold) == 40 and all(r["status"] == "verified" for r in gold)
    selected_hash = hashlib.sha256(json.dumps(gold, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    # This report diagnoses the original unchunked baseline.
    pipe = module.LiteratureQAPipeline(api_key="offline-only", local_files_only=True,
                                     alias_expansion=False, chunking_strategy="none")
    texts = [module.build_text(a) for a in pipe.articles]
    ids = [str(a["pmid"]) for a in pipe.articles]
    assert len(ids) == len(set(ids))
    tokenizer = pipe.model.tokenizer
    max_len = pipe.model.max_seq_length
    doc_audit, visible_ends = [], {}
    for article, text in zip(pipe.articles, texts):
        full = tokenizer(text, truncation=False)["input_ids"]
        truncated = tokenizer(text, truncation=True, max_length=max_len, return_offsets_mapping=True)
        actual = pipe.model.tokenize([text])["input_ids"][0].tolist()
        assert truncated["input_ids"] == actual, article["pmid"]
        end = max(b for a, b in truncated["offset_mapping"])
        visible_ends[str(article["pmid"])] = end
        doc_audit.append({"pmid": str(article["pmid"]), "title": article["title"],
                          "empty_abstract": not article["abstract"].strip(),
                          "full_token_count": len(full), "model_token_count": len(actual),
                          "truncated_for_embedding": len(full) > max_len, "visible_character_end": end})
    articles = {str(a["pmid"]): a for a in pipe.articles}
    gold_visibility = []
    for row in gold:
        for pmid, quote in zip(split_list(row["gold_pmids"]), split_list(row["evidence_sentences"], "||")):
            text = module.build_text(articles[pmid])
            pieces = re.split(r"\s*\[\s*\.\.\.\s*\]\s*", quote)
            found = [text.find(piece) for piece in pieces]
            gold_visibility.append({"qid": row["qid"], "pmid": pmid,
                "pieces": [{"text": piece, "in_source": start >= 0,
                            "fully_visible_to_embedding": start >= 0 and start + len(piece) <= visible_ends[pmid]}
                           for piece, start in zip(pieces, found)]})
    vectors = pipe.index.reconstruct_n(0, len(ids))
    norms = np.linalg.norm(vectors, axis=1)
    cache, index_errors = {}, []
    def score(query):
        if query in cache:
            return cache[query]
        docs = pipe.retrieve(query, k=len(ids), expand=False)
        by_id = {str(a["pmid"]): a for a in docs}
        dense = [by_id[p]["dense_score"] for p in ids]
        bm25 = [by_id[p]["bm25_score"] for p in ids]
        fused = [by_id[p]["fused_score"] for p in ids]
        # Independent brute-force vector distances check the exact FAISS index.
        qv = pipe.model.encode([query])[0]
        squared = np.sum((vectors - qv) ** 2, axis=1)
        error = float(np.max(np.abs(squared + np.asarray(dense))))
        index_errors.append(error)
        assert np.allclose(squared, -np.asarray(dense), atol=1e-5, rtol=1e-5), query
        cosine = vectors @ qv / (norms * np.linalg.norm(qv))
        norm_dense, norm_bm25 = minmax(dense), minmax(bm25)
        orders = {name: [ids[i] for i in top_k(values, len(ids))]
                  for name, values in (("dense", dense), ("bm25", bm25), ("hybrid", fused),
                                       ("dense_cosine", cosine.tolist()))}
        assert orders["hybrid"] == [str(a["pmid"]) for a in docs]
        cache[query] = {"rankings": orders, "scores": {
            p: {"dense": dense[i], "bm25": bm25[i], "hybrid": fused[i],
                "dense_normalized": norm_dense[i], "bm25_normalized": norm_bm25[i]}
            for i, p in enumerate(ids)}}
        return cache[query]
    records = []
    for row in gold:
        qid = row["qid"]
        gold_ids = split_list(row["gold_pmids"]) if row["should_abstain"] != "1" else []
        for language, query in (("original_english", row["question_en"]),):
            for expansion in (False, True):
                actual_query = expand_query(query) if expansion else query
                scores = score(actual_query)

                branches = {}
                for branch, ranking in scores["rankings"].items():
                    branches[branch] = {"ranking": ranking,
                        "gold_ranks": {p: ranking.index(p) + 1 for p in gold_ids},
                        "metrics": {str(k): retrieval_metrics(gold_ids, ranking[:k]) if gold_ids else None
                                    for k in (5, 20)},
                        "gold_in_top20_not_top5": [p for p in gold_ids if p in ranking[5:20]],
                        "gold_beyond_top20": [p for p in gold_ids if p not in ranking[:20]]}
                records.append({"qid": qid, "language": language, "expansion": expansion,
                    "expansion_applied": query != actual_query, "query": actual_query,
                    "gold_pmids": gold_ids, "branches": branches, "scores": scores["scores"]})
        if len(records) // 2 % 10 == 0:
            print(f"Diagnosed {len(records) // 2}/40 dev", flush=True)
    summaries = []
    for language in ("original_english",):
        for expansion in (False, True):
            group = [r for r in records if r["language"] == language and r["expansion"] == expansion and r["gold_pmids"]]
            assert len(group) == 35
            for branch in ("dense", "bm25", "hybrid", "dense_cosine"):
                for k in (5, 20):
                    metrics = [r["branches"][branch]["metrics"][str(k)] for r in group]
                    summaries.append({"language": language, "expansion": expansion, "branch": branch, "k": k,
                        "n": 35, "hit_count": sum(m["hit"] for m in metrics),
                        "mean_recall": sum(m["recall"] for m in metrics) / 35,
                        "mrr": sum(m["mrr"] for m in metrics) / 35,
                        "all_gold_covered_count": sum(m["recall"] == 1 for m in metrics)})
    alias_focus = []
    for qid in ("Q01", "Q45"):
        query = next(row["question_en"] for row in gold if row["qid"] == qid)
        for variant in drug_query_variants(query):
            actual = expand_query(variant)
            alias_focus.append({"qid": qid, "query": actual, **score(actual)})
    files = ["scripts/experiments/diagnose_retrieval_layers.py", "src/pipeline.py", "src/retrieval/query_expansion.py",
             "src/retrieval/bm25.py", "src/retrieval/hybrid.py",
             "data/raw/pubmed_articles.json", "data/gold_set/split_v1.csv"]
    report = {"scope": "40 fixed dev; offline; no API, new answers, model download or test; default aliases OFF",
        "source_sha256": {p: digest(ROOT / p) for p in files}, "selected_dev_sha256": selected_hash,
        "model": {"name": module.DEFAULT_MODEL, "max_seq_length": max_len, "modules": str(pipe.model),
                  "vector_norm_min": float(norms.min()), "vector_norm_max": float(norms.max())},
        "index": {"type": type(pipe.index).__name__, "n_vectors": len(ids),
                  "compared_queries": len(cache), "max_distance_error": max(index_errors),
                  "all_distances_match_bruteforce": True},
        "data_audit": doc_audit, "gold_quote_visibility": gold_visibility,
        "summary": summaries, "records": records,
        "alias_focus": alias_focus}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("x", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({"index": report["index"], "model": report["model"],
                      "truncated_pmids": [r["pmid"] for r in doc_audit if r["truncated_for_embedding"]],
                      "summary": [r for r in summaries if r["language"] == "original_english" and r["expansion"]]},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
