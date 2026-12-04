"""Independently recompute recorded spans, winner selection, ranks and context checks."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report_dir", type=Path)
    args = parser.parse_args()
    report, plan = read(args.report_dir / "report.json"), read(args.report_dir / "plan.json")
    assert report["source_sha256"] == plan["source_sha256"]
    for path, digest in report["source_sha256"].items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest
    saved = ROOT / "data/eval/chunking_boundary_fix_20261204_v2"
    fixtures = {f["id"]: f for f in read(saved / "fixtures.json")}
    old = {r["id"]: r for r in read(saved / "report.json")["records"]}
    articles = {str(a["pmid"]): a for a in read(ROOT / "data/raw/pubmed_articles.json")}
    structural = {r["id"]: r for r in report["structural"]}
    assert len(structural) == len(report["structural"]) == 22
    for r in structural.values():
        a, chunks = fixtures[r["id"]]["article"], old[r["id"]]["chunks"]
        for name in ("condition", "result", "joint"):
            start, end = r["spans"][name]
            if name != "joint":
                assert a["abstract"][start:end] == r[f"{name}_text"]
            matches = [c["chunk_id"] for c in chunks if c["start_char"] <= start and end <= c["end_char"]]
            assert matches == r["contained"][name]
        assert r["contained"]["condition"] and r["contained"]["result"]
    assert len(report["observations"]) == 66
    assert len({(r["id"], r["query_kind"]) for r in report["observations"]}) == 66
    for r in report["observations"]:
        a = fixtures[r["id"]]["article"]
        pmid = str(a["pmid"])
        chunks = {c["chunk_id"]: c for c in old[r["id"]]["chunks"]}
        spans = structural[r["id"]]["spans"]
        assert r["query"] == plan["queries"][r["query_kind"]]
        scores = r["chunk_scores"]
        assert len(scores) == len(chunks) and {v["chunk_id"] for v in scores} == set(chunks)
        best = max(scores, key=lambda c: c["score"])
        assert best["chunk_id"] == r["best_chunk"] and best["score"] == r["dense_score"]
        c = chunks[r["best_chunk"]]
        expected = {name: c["start_char"] <= start and end <= c["end_char"] for name, (start, end) in spans.items()}
        assert r["best_chunk_contains"] == expected
        assert r["counterfactual_best_chunk_only_contains_joint"] == expected["joint"]
        assert r["joint_available_somewhere"] == bool(structural[r["id"]]["contained"]["joint"])
        for kind in ("dense", "hybrid"):
            ranking = r[f"{kind}_ranking"]
            assert len(ranking) == 51 and set(ranking) == set(articles) | {pmid}
            assert r[f"{kind}_rank"] == ranking.index(pmid) + 1
        lookup = dict(articles, **{pmid: a})
        # Rebuild only the source block independently of the diagnostic's prompt parsing.
        context = "\n\n".join(f"[PMID: {p}] {lookup[p]['title']}\n{lookup[p]['abstract']}" for p in r["hybrid_ranking"][:5])
        joint_start, joint_end = spans["joint"]
        expected_context = {"full_abstract": a["abstract"] in context,
                            "condition": structural[r["id"]]["condition_text"] in context,
                            "result": structural[r["id"]]["result_text"] in context,
                            "joint": a["abstract"][joint_start:joint_end] in context}
        assert r["prompt_context_contains"] == expected_context
    for s in report["summary"]:
        group = [r for r in report["observations"] if r["query_kind"] == s["query_kind"] and r["joint_available_somewhere"] == s["joint_available_somewhere"]]
        assert s["n"] == len(group)
        for name in ("condition", "result", "joint"):
            assert s[f"winner_has_{name}"] == sum(r["best_chunk_contains"][name] for r in group)
        for kind in ("dense", "hybrid"):
            assert s[f"{kind}_top5_target"] == sum(r[f"{kind}_rank"] <= 5 for r in group)
        assert s["hybrid_rank_range"] == [min(r["hybrid_rank"] for r in group), max(r["hybrid_rank"] for r in group)]
        assert s["full_prompt_has_joint"] == sum(r["prompt_context_contains"]["joint"] for r in group)
    output = {"hashes_match": True, "structural_cases": 22, "observations_recomputed": 66,
              "summary_groups_recomputed": len(report["summary"]),
              "winner_selection_and_source_spans_match": True, "prompt_source_blocks_match": True,
              "limit": "Does not re-encode embeddings or evaluate generated answers."}
    with (args.report_dir / "audit.json").open("x", encoding="utf-8") as f:
        json.dump(output, f, indent=2)
        f.write("\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
