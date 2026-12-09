"""Recompute chunking report integrity and metrics without loading an embedding model."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report_dir", type=Path)
    args = parser.parse_args()
    report = json.loads((args.report_dir / "report.json").read_text(encoding="utf-8"))
    plan = json.loads((args.report_dir / "plan.json").read_text(encoding="utf-8"))
    chunk_limit, model_limit = plan["fixed"]["chunk_limit"], plan["fixed"]["model_limit"]
    assert 0 <= plan["fixed"]["overlap_tokens"] < chunk_limit <= model_limit == 512
    assert report["source_sha256"] == plan["source_sha256"]
    for path, expected in report["source_sha256"].items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected, path
    articles = {str(a["pmid"]): a for a in json.loads(
        (ROOT / "data/raw/pubmed_articles.json").read_text(encoding="utf-8"))}
    baseline = "baseline_truncated"
    strategies = [s for s in report["chunks"] if s != baseline]
    groups = {}
    for strategy in strategies:
        by_pmid = defaultdict(list)
        chunks = report["chunks"][strategy]
        assert len({c["chunk_id"] for c in chunks}) == len(chunks)
        for c in chunks:
            a = articles[c["pmid"]]
            assert c["text"] == a["title"] + " " + a["abstract"][c["start_char"]:c["end_char"]]
            assert c["token_count"] <= (model_limit if c["boundary"] == "unchanged" else chunk_limit)
            by_pmid[c["pmid"]].append(c)
        assert set(by_pmid) == set(articles)
        for pmid, group in by_pmid.items():
            covered = 0
            for c in sorted(group, key=lambda c: c["start_char"]):
                assert 0 <= c["start_char"] <= covered <= len(articles[pmid]["abstract"])
                covered = max(covered, c["end_char"])
            assert covered == len(articles[pmid]["abstract"])
        groups[strategy] = by_pmid
    missing = {}
    for strategy, chunks in report["chunks"].items():
        missing[strategy] = 0
        for v in report["gold_piece_visibility"]:
            assert articles[v["pmid"]]["abstract"][v["start_char"]:v["end_char"]] == v["piece"]
            matches = [c["chunk_id"] for c in chunks if c["pmid"] == v["pmid"]
                       and c["start_char"] <= v["start_char"] and v["end_char"] <= c["end_char"]]
            assert matches == v["complete_in_one_chunk"][strategy]
            missing[strategy] += not matches
    assert len(report["records"]) == 40
    aggregates = defaultdict(list)
    max_short_delta = 0.0
    for record in report["records"]:
        gold = set(record["gold_pmids"])
        old = record["strategies"][baseline]
        for strategy, data in record["strategies"].items():
            for pmid, scores in data["scores"].items():
                assert scores["bm25"] == old["scores"][pmid]["bm25"]
                if strategy != baseline and groups[strategy][pmid][0]["boundary"] == "unchanged":
                    delta = abs(scores["dense"] - old["scores"][pmid]["dense"])
                    max_short_delta = max(max_short_delta, delta)
                    assert delta < 1e-6
            for branch, data_branch in data["branches"].items():
                ranked = data_branch["ranking"]
                assert len(ranked) == 50 and set(ranked) == set(articles)
                assert all(data["scores"][a][branch] >= data["scores"][b][branch]
                           for a, b in zip(ranked, ranked[1:]))
                assert data_branch["gold_ranks"] == {p: ranked.index(p) + 1 for p in record["gold_pmids"]}
                old_top = old["branches"][branch]["ranking"][:5]
                assert set(data_branch["gold_gained_top5"]) == gold & (set(ranked[:5]) - set(old_top))
                assert set(data_branch["gold_lost_top5"]) == gold & (set(old_top) - set(ranked[:5]))
                for k in (5, 20):
                    if not gold:
                        assert data_branch["metrics"][str(k)] is None
                        continue
                    found = [i + 1 for i, p in enumerate(ranked[:k]) if p in gold]
                    values = {"hit": int(bool(found)), "recall": len(found) / len(gold),
                              "mrr": 1 / min(found) if found else 0}
                    for metric, value in values.items():
                        assert abs(data_branch["metrics"][str(k)][metric] - value) < 1e-12
                    aggregates[(record["language"], strategy, branch, k)].append(values)
    for summary in report["summary"]:
        values = aggregates[(summary["language"], summary["strategy"], summary["branch"], summary["k"])]
        assert len(values) == summary["n"] == 35
        assert summary["hit_count"] == sum(v["hit"] for v in values)
        assert abs(summary["mean_recall"] - sum(v["recall"] for v in values) / 35) < 1e-12
        assert abs(summary["mrr"] - sum(v["mrr"] for v in values) / 35) < 1e-12
    output = {"source_hashes_match": True,
              "source_hash_scope": "unchanged dependencies; archived code hashes are not revalidated", "source_spans_and_coverage_pass": True,
              "chunk_limit": chunk_limit, "model_limit": model_limit,
              "bm25_unchanged": True, "record_count": len(report["records"]),
              "aggregate_groups_recomputed": len(aggregates),
              "gold_piece_count": len(report["gold_piece_visibility"]), "missing_pieces": missing,
              "max_unchanged_document_dense_roundoff": max_short_delta,
              "long_document_chunk_counts": {s: {p: len(g) for p, g in groups[s].items() if len(g) > 1}
                                             for s in strategies},
              "boundary_counts": {s: dict(Counter(c["boundary"] for c in report["chunks"][s]))
                                  for s in strategies}}
    with (args.report_dir / "audit.json").open("x", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
