"""Compare token and sentence chunking on long abstracts in the dev corpus.

Keep BM25 at document level and pool dense scores by PMID before 0.6/0.4 fusion.
Uses local embeddings and leaves runtime defaults unchanged.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import time

if __package__:
    from .dev_data import ROOT, read_dev, digest
else:
    from dev_data import ROOT, read_dev, digest
import numpy as np
from src import pipeline as module
from src.evaluation.metrics import retrieval_metrics, split_list
from src.retrieval.hybrid import fuse_scores, top_k
from src.retrieval.query_expansion import expand_query
from src.retrieval.chunking_experiment import chunk_article


def save(path, data):
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--chunk-limit", type=int, default=384,
                        help="Total tokens per new chunk, including title and special tokens (max 512).")
    parser.add_argument("--overlap", type=int, default=64,
                        help="Abstract-token overlap budget; sentence mode repeats whole trailing sentences only.")
    args = parser.parse_args()
    if not 0 <= args.overlap < args.chunk_limit <= 512:
        parser.error("Require 0 <= overlap < chunk-limit <= 512")
    candidates = ((f"token_{args.chunk_limit}_{args.overlap}", "token"),
                  (f"sentence_{args.chunk_limit}_upto{args.overlap}", "sentence"))
    args.out_dir.mkdir(parents=True, exist_ok=False)
    def forbidden(*args, **kwargs):
        raise AssertionError("No API calls allowed in this experiment")
    module.call_llm = forbidden
    gold = read_dev()
    assert len(gold) == 40 and all(r["status"] == "verified" for r in gold)
    selected_hash = hashlib.sha256(json.dumps(gold, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    files = ["scripts/experiments/compare_long_abstract_chunks.py", "src/retrieval/chunking_experiment.py",
             "src/retrieval/text_boundaries.py",
             "src/pipeline.py", "src/retrieval/bm25.py", "src/retrieval/hybrid.py",
             "src/retrieval/query_expansion.py", "src/evaluation/metrics.py",
             "data/raw/pubmed_articles.json", "data/gold_set/split_v1.csv"]
    hashes = {p: digest(ROOT / p) for p in files}
    save(args.out_dir / "plan.json", {
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "40 English dev questions, 35 scored; offline, no sealed test",
        "selected_dev_sha256": selected_hash, "qids": [r["qid"] for r in gold],
        "source_sha256": hashes,
        "fixed": {"model": module.DEFAULT_MODEL, "model_limit": 512, "chunk_limit": args.chunk_limit,
                  "overlap_tokens": args.overlap, "only_split_over_model_limit": True,
                  "repeat_title": True, "dense_aggregation": "max per PMID",
                  "bm25": "original full title+abstract per document, unchanged",
                  "alpha": 0.6, "final_k": 5, "diagnostic_k": 20,
                  "alias_expansion": False, "mechanism_expansion": "existing rule unchanged"},
        "candidates": ["baseline_truncated", *[name for name, _ in candidates]],
        "checks_before_ranking": ["complete source coverage", "exact source spans", "no model input truncation",
                                  "PMID preserved", "unchanged short documents", "gold quote completeness"],
        "decision": "compare English queries, gains and losses; no automatic production switch; no size sweep",
    })
    # Historical one-vector-per-document baseline, independent of runtime default.
    pipe = module.LiteratureQAPipeline(api_key="offline-only", local_files_only=True,
                                     alias_expansion=False, chunking_strategy="none")
    assert pipe.model.max_seq_length == 512
    tokenizer = pipe.model.tokenizer
    articles = pipe.articles
    ids = [str(a["pmid"]) for a in articles]
    vectors = pipe.index.reconstruct_n(0, len(ids))
    chunks, vector_sets, timing = {}, {}, {}
    for name, strategy in candidates:
        started = time.perf_counter()
        current, new_texts, pending = [], [], []
        reused = []
        for index, article in enumerate(articles):
            group = chunk_article(article, tokenizer, strategy=strategy,
                                  chunk_limit=args.chunk_limit, overlap=args.overlap)
            for c in group:
                actual_ids = pipe.model.tokenize([c["text"]])["input_ids"][0].tolist()
                full_ids = tokenizer(c["text"], truncation=False)["input_ids"]
                assert actual_ids == full_ids and len(full_ids) == c["token_count"] <= 512
                if c["boundary"] == "unchanged":
                    assert c["text"] == module.build_text(article)
                    reused.append((len(current), vectors[index]))
                else:
                    assert c["token_count"] <= args.chunk_limit
                    pending.append(len(current))
                    new_texts.append(c["text"])
                current.append(c)
        all_vectors = np.empty((len(current), vectors.shape[1]), dtype=np.float32)
        for i, vector in reused:
            all_vectors[i] = vector
        if new_texts:
            all_vectors[pending] = pipe.model.encode(new_texts, batch_size=16, show_progress_bar=False)
        chunks[name], vector_sets[name] = current, all_vectors
        timing[name] = {"prepare_encode_seconds": time.perf_counter() - started,
                        "n_vectors": len(current), "n_new_vectors": len(pending), "n_reused_vectors": len(reused)}
    # Baseline spans describe the source portion actually visible to the encoder.
    baseline_chunks = []
    for article in articles:
        full_text = module.build_text(article)
        enc = tokenizer(full_text, truncation=True, max_length=512, return_offsets_mapping=True)
        visible_end = max(b for a, b in enc["offset_mapping"])
        abstract_end = max(0, min(len(article["abstract"]), visible_end - len(article["title"]) - 1))
        baseline_chunks.append({"pmid": str(article["pmid"]), "chunk_id": f"{article['pmid']}:baseline",
            "start_char": 0, "end_char": abstract_end, "text": full_text,
            "token_count": len(enc["input_ids"]),
            "full_token_count": len(tokenizer(full_text, truncation=False)["input_ids"]),
            "boundary": "baseline_encoder_visible_prefix"})
    chunks["baseline_truncated"] = baseline_chunks
    visibility = []
    by_id = {str(a["pmid"]): a for a in articles}
    for row in gold:
        pmids, quotes = split_list(row["gold_pmids"]), split_list(row["evidence_sentences"], "||")
        assert len(pmids) == len(quotes), row["qid"]
        for pmid, quote in zip(pmids, quotes):
            pieces = re.split(r"\s*\[\s*\.\.\.\s*\]\s*", quote)
            for piece in pieces:
                start = by_id[pmid]["abstract"].find(piece)
                assert start >= 0, (row["qid"], pmid)
                end = start + len(piece)
                visibility.append({"qid": row["qid"], "pmid": pmid, "piece": piece,
                    "start_char": start, "end_char": end,
                    "complete_in_one_chunk": {name: [c["chunk_id"] for c in group if c["pmid"] == pmid
                        and c["start_char"] <= start and end <= c["end_char"]] for name, group in chunks.items()}})
    owners = {name: {p: [i for i, c in enumerate(group) if c["pmid"] == p] for p in ids}
              for name, group in chunks.items()}
    cache, records = {}, []
    for row in gold:
        qid = row["qid"]
        gold_pmids = split_list(row["gold_pmids"]) if row["should_abstain"] != "1" else []
        for language, question in (("original_english", row["question_en"]),):
            query = expand_query(question)
            if query not in cache:
                docs = pipe.retrieve(query, k=len(ids), expand=False)
                doc_map = {str(d["pmid"]): d for d in docs}
                bm25 = [doc_map[p]["bm25_score"] for p in ids]
                qvec = pipe.model.encode([query])[0]
                dense_scores = {"baseline_truncated": [doc_map[p]["dense_score"] for p in ids]}
                winners = {"baseline_truncated": {p: f"{p}:baseline" for p in ids}}
                for name, cv in vector_sets.items():
                    scores = -np.sum((cv - qvec) ** 2, axis=1)
                    best = {p: max(owners[name][p], key=lambda i: float(scores[i])) for p in ids}
                    dense_scores[name] = [float(scores[best[p]]) for p in ids]
                    winners[name] = {p: chunks[name][i]["chunk_id"] for p, i in best.items()}
                cache[query] = {}
                for name, dense in dense_scores.items():
                    hybrid = fuse_scores(dense, bm25, pipe.alpha)
                    cache[query][name] = {"rankings": {"dense": [ids[i] for i in top_k(dense, len(ids))],
                        "hybrid": [ids[i] for i in top_k(hybrid, len(ids))]},
                        "scores": {p: {"dense": dense[i], "bm25": bm25[i], "hybrid": hybrid[i],
                                       "best_chunk": winners[name][p]} for i, p in enumerate(ids)}}

            record = {"qid": qid, "language": language, "query": query, "gold_pmids": gold_pmids, "strategies": {}}
            for name, value in cache[query].items():
                record["strategies"][name] = {"scores": value["scores"], "branches": {}}
                for branch, ranking in value["rankings"].items():
                    old_top = cache[query]["baseline_truncated"]["rankings"][branch][:5]
                    record["strategies"][name]["branches"][branch] = {
                        "ranking": ranking, "gold_ranks": {p: ranking.index(p) + 1 for p in gold_pmids},
                        "metrics": {str(k): retrieval_metrics(gold_pmids, ranking[:k]) if gold_pmids else None for k in (5, 20)},
                        "gold_gained_top5": [p for p in gold_pmids if p not in old_top and p in ranking[:5]],
                        "gold_lost_top5": [p for p in gold_pmids if p in old_top and p not in ranking[:5]]}
            records.append(record)
        if len(records) % 20 == 0:
            print(f"Compared {len(records)}/40 English dev questions", flush=True)
    summary = []
    for language in ("original_english",):
        selected = [r for r in records if r["language"] == language and r["gold_pmids"]]
        assert len(selected) == 35
        for name in chunks:
            for branch in ("dense", "hybrid"):
                for k in (5, 20):
                    metrics = [r["strategies"][name]["branches"][branch]["metrics"][str(k)] for r in selected]
                    summary.append({"language": language, "strategy": name, "branch": branch, "k": k,
                        "n": 35, "hit_count": sum(m["hit"] for m in metrics),
                        "mean_recall": sum(m["recall"] for m in metrics) / 35,
                        "mrr": sum(m["mrr"] for m in metrics) / 35,
                        "gold_gained_qids_at5": [r["qid"] for r in selected if r["strategies"][name]["branches"][branch]["gold_gained_top5"]],
                        "gold_lost_qids_at5": [r["qid"] for r in selected if r["strategies"][name]["branches"][branch]["gold_lost_top5"]]})
    assert {p: digest(ROOT / p) for p in files} == hashes
    report = {"source_sha256": hashes, "summary": summary, "chunks": chunks,
              "gold_piece_visibility": visibility, "build_observations": timing,
              "records": records, "production_changed": False}
    save(args.out_dir / "report.json", report)
    print(json.dumps({"build": timing, "visibility_missing_pieces": {
        name: sum(not v["complete_in_one_chunk"][name] for v in visibility) for name in chunks},
        "summary": [s for s in summary if s["branch"] == "hybrid" and s["k"] == 5]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
