"""Trace cross-sentence context through encoding, chunk selection, retrieval and prompts.

Uses synthetic position probes against the 50-document corpus. These probes
check context availability, not clinical correctness or hard-negative retrieval.
"""
from collections import Counter
from datetime import datetime, timezone
import argparse
import json
from pathlib import Path

if __package__:
    from .validate_chunking_stability import ROOT, SentenceTransformer, digest, save
else:
    from validate_chunking_stability import ROOT, SentenceTransformer, digest, save
import numpy as np
from src import pipeline
from src.retrieval.bm25 import BM25Index, tokenize
from src.retrieval.chunking_experiment import chunk_article
from src.retrieval.hybrid import fuse_scores, top_k

QUERIES = {
    "population": "Which population was eligible for the compound ALPHA comparison?",
    "result": "Did compound ALPHA at 10 mg improve endpoint X compared with control after 24 hours?",
    "joint": "Did compound ALPHA at 10 mg improve endpoint X compared with control after 24 hours in adults?",
}


def visible(chunk, start, end):
    return chunk["start_char"] <= start and end <= chunk["end_char"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=False)
    fixture_path = "data/eval/chunking_boundary_fix_20261204_v2/fixtures.json"
    old_path = "data/eval/chunking_boundary_fix_20261204_v2/report.json"
    paths = ["scripts/experiments/diagnose_cross_sentence_context.py", "scripts/experiments/validate_chunking_stability.py",
             "src/retrieval/chunking_experiment.py", "src/retrieval/text_boundaries.py",
             "src/retrieval/bm25.py", "src/retrieval/hybrid.py", "src/pipeline.py",
             "data/raw/pubmed_articles.json", fixture_path, old_path]
    hashes = {p: digest(ROOT / p) for p in paths}
    fixtures = [f for f in json.loads((ROOT / fixture_path).read_text(encoding="utf-8"))
                if f["family"] == "long_cross_sentence"]
    previous = {r["id"]: r for r in json.loads((ROOT / old_path).read_text(encoding="utf-8"))["records"]}
    assert len(fixtures) == 22
    save(args.out_dir / "plan.json", {
        "started_utc": datetime.now(timezone.utc).isoformat(), "source_sha256": hashes,
        "queries": QUERIES, "fixtures": [f["id"] for f in fixtures],
        "fixed": {"model": "BAAI/bge-small-en-v1.5", "chunk_limit": 384, "overlap": 64,
                  "dense_aggregation": "max per document", "alpha": 0.6, "k": 5},
        "design": "Each positional variant separately competes with the same 50 existing documents; never with its 21 duplicates.",
        "diagnostic_only": "Encode the joint fact separately for similarity inspection, never add it to the candidate pool.",
        "limits": "Authored questions, synthetic ALPHA facts, weak background negatives; no retrieval-generalization or answer-accuracy claim.",
        "excluded": ["API", "new answers", "sealed test", "chunker changes", "default pipeline changes"]})
    def forbidden(*args, **kwargs):
        raise AssertionError("No API calls allowed")
    pipeline.call_llm = forbidden
    model = SentenceTransformer("BAAI/bge-small-en-v1.5", local_files_only=True)
    assert model.max_seq_length == 512
    tokenizer = model.tokenizer
    corpus = json.loads((ROOT / "data/raw/pubmed_articles.json").read_text(encoding="utf-8"))
    background = [chunk_article(a, tokenizer, strategy="sentence") for a in corpus]
    case_data = []
    reference_bow = None
    for f in fixtures:
        a, probe = f["article"], f["probes"][0]
        chunks = chunk_article(a, tokenizer, strategy="sentence")
        assert chunks == previous[f["id"]]["chunks"]
        start, end = probe["start_char"], probe["end_char"]
        fact = a["abstract"][start:end]
        split = fact.index("The investigator recorded")
        first = fact[:split].rstrip()
        second = fact[split:]
        spans = {"condition": [start, start + len(first)], "result": [start + split, end], "joint": [start, end]}
        contained = {name: [c["chunk_id"] for c in chunks if visible(c, *span)] for name, span in spans.items()}
        assert contained["condition"] and contained["result"]
        assert contained["joint"] == previous[f["id"]]["probes"][0]["complete_in_one_chunk"]
        bow = Counter(tokenize(pipeline.build_text(a)))
        if reference_bow is None:
            reference_bow = bow
        assert bow == reference_bow, "Position fixtures changed BM25 term frequencies"
        case_data.append({"id": f["id"], "article": a, "chunks": chunks, "spans": spans,
                          "contained": contained, "fact": fact, "condition_text": first, "result_text": second})
    all_texts = [c["text"] for group in background for c in group]
    all_texts += [c["text"] for r in case_data for c in r["chunks"]]
    joint_text = "Synthetic " + case_data[0]["fact"]
    assert all(r["fact"] == case_data[0]["fact"] for r in case_data)
    all_texts.append(joint_text)
    unique = list(dict.fromkeys(all_texts))
    for text in unique:
        assert model.tokenize([text])["input_ids"][0].tolist() == tokenizer(text, truncation=False)["input_ids"]
    vectors = model.encode(unique, batch_size=16, show_progress_bar=False)
    encoded = dict(zip(unique, vectors))
    query_vecs = model.encode(list(QUERIES.values()), show_progress_bar=False)
    background_texts = [pipeline.build_text(a) for a in corpus]
    background_ids = [str(a["pmid"]) for a in corpus]
    observations, structural, bm25_reference = [], [], {}
    for r in case_data:
        a, chunks = r["article"], r["chunks"]
        bm25 = BM25Index(background_texts + [pipeline.build_text(a)])
        structural.append({"id": r["id"], "spans": r["spans"], "contained": r["contained"],
            "condition_text": r["condition_text"], "result_text": r["result_text"],
            "condition_tokens": len(tokenizer(r["condition_text"], add_special_tokens=False)["input_ids"]),
            "result_tokens": len(tokenizer(r["result_text"], add_special_tokens=False)["input_ids"]),
            "joint_with_title_tokens": len(tokenizer("Synthetic " + r["fact"])["input_ids"]),
            "intersecting_chunks": [c for c in chunks if c["start_char"] < r["spans"]["joint"][1] and r["spans"]["joint"][0] < c["end_char"]]})
        for (kind, question), qvec in zip(QUERIES.items(), query_vecs):
            score = lambda text: -float(np.sum((encoded[text] - qvec) ** 2))
            chunk_scores = [score(c["text"]) for c in chunks]
            winner = top_k(chunk_scores, 1)[0]
            dense = [max(score(c["text"]) for c in group) for group in background] + [chunk_scores[winner]]
            lexical = bm25.get_scores(question)
            if kind not in bm25_reference:
                bm25_reference[kind] = lexical
            assert np.allclose(lexical, bm25_reference[kind], rtol=0, atol=1e-12)
            hybrid = fuse_scores(dense, lexical, 0.6)
            ids = background_ids + [str(a["pmid"])]
            dense_order, hybrid_order = top_k(dense, 51), top_k(hybrid, 51)
            selected = [(corpus + [a])[i] for i in hybrid_order[:5]]
            prompt = pipeline.build_structured_prompt(question, selected)
            context = prompt.split("【文献资料】\n", 1)[1].split("\n\n【用户问题】", 1)[0]
            full_prompt = pipeline.build_structured_prompt(question, [a])
            assert pipeline.build_text(a) != "" and a["abstract"] in full_prompt
            chosen = chunks[winner]
            observations.append({"id": r["id"], "query_kind": kind, "query": question,
                "joint_available_somewhere": bool(r["contained"]["joint"]),
                "best_chunk": chosen["chunk_id"], "best_chunk_span": [chosen["start_char"], chosen["end_char"]],
                "best_chunk_contains": {name: visible(chosen, *span) for name, span in r["spans"].items()},
                "chunk_scores": [{"chunk_id": c["chunk_id"], "score": s} for c, s in zip(chunks, chunk_scores)],
                "dense_score": dense[-1], "bm25_score": lexical[-1], "hybrid_score": hybrid[-1],
                "joint_only_diagnostic_dense_score": score(joint_text),
                "dense_rank": dense_order.index(50) + 1, "hybrid_rank": hybrid_order.index(50) + 1,
                "dense_ranking": [ids[i] for i in dense_order], "hybrid_ranking": [ids[i] for i in hybrid_order],
                "prompt_context_contains": {"full_abstract": a["abstract"] in context,
                    "condition": r["condition_text"] in context, "result": r["result_text"] in context,
                    "joint": r["fact"] in context},
                "counterfactual_best_chunk_only_contains_joint": visible(chosen, *r["spans"]["joint"])})
    summary = []
    for kind in QUERIES:
        for joint in (False, True):
            group = [r for r in observations if r["query_kind"] == kind and r["joint_available_somewhere"] == joint]
            summary.append({"query_kind": kind, "joint_available_somewhere": joint, "n": len(group),
                "winner_has_condition": sum(r["best_chunk_contains"]["condition"] for r in group),
                "winner_has_result": sum(r["best_chunk_contains"]["result"] for r in group),
                "winner_has_joint": sum(r["best_chunk_contains"]["joint"] for r in group),
                "dense_top5_target": sum(r["dense_rank"] <= 5 for r in group),
                "hybrid_top5_target": sum(r["hybrid_rank"] <= 5 for r in group),
                "hybrid_rank_range": [min(r["hybrid_rank"] for r in group), max(r["hybrid_rank"] for r in group)],
                "full_prompt_has_joint": sum(r["prompt_context_contains"]["joint"] for r in group)})
    assert {p: digest(ROOT / p) for p in paths} == hashes
    save(args.out_dir / "report.json", {"source_sha256": hashes, "structural": structural,
        "observations": observations, "summary": summary, "unique_texts_encoded": len(unique),
        "bm25_equal_across_positions": True, "production_changed": False,
        "limitations": "Synthetic probes with weak negative documents. Prompt visibility is not evidence that generation uses the condition correctly. No answers generated."})
    print(json.dumps({"unique_texts_encoded": len(unique), "summary": summary}, indent=2))


if __name__ == "__main__":
    main()
