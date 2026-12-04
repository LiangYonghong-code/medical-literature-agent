"""Independently audit saved layer metrics and summarize candidate-pool coverage."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    report = json.loads(args.input.read_text(encoding="utf-8"))
    for name, expected in report["source_sha256"].items():
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    assert len(report["records"]) == 80
    assert len({(r["qid"], r["language"], r["expansion"]) for r in report["records"]}) == 80
    ids = {r["pmid"] for r in report["data_audit"]}
    for record in report["records"]:
        for branch in record["branches"].values():
            ranking = branch["ranking"]
            assert len(ranking) == len(set(ranking)) == len(ids) and set(ranking) == ids
            for k, metric in branch["metrics"].items():
                if metric is None:
                    assert not record["gold_pmids"]
                    continue
                hits = set(record["gold_pmids"]) & set(ranking[:int(k)])
                first = min((ranking.index(p) + 1 for p in hits), default=0)
                assert metric["n_hits"] == len(hits)
                assert metric["recall"] == len(hits) / len(record["gold_pmids"])
                assert metric["mrr"] == (1 / first if first else 0)
    for summary in report["summary"]:
        rows = [r for r in report["records"] if r["language"] == summary["language"]
                and r["expansion"] == summary["expansion"] and r["gold_pmids"]]
        metrics = [r["branches"][summary["branch"]]["metrics"][str(summary["k"])] for r in rows]
        assert len(metrics) == summary["n"] == 35
        assert sum(m["hit"] for m in metrics) == summary["hit_count"]
        assert abs(sum(m["recall"] for m in metrics) / 35 - summary["mean_recall"]) < 1e-12
        assert abs(sum(m["mrr"] for m in metrics) / 35 - summary["mrr"]) < 1e-12
    union = []
    for row in report["records"]:
        if row["language"] != "original_english" or not row["expansion"] or not row["gold_pmids"]:
            continue
        pool = set(row["branches"]["dense"]["ranking"][:20]) | set(row["branches"]["bm25"]["ranking"][:20])
        union.append({"qid": row["qid"], "candidate_count": len(pool), "candidate_pmids": sorted(pool),
                      "gold_recall": len(pool & set(row["gold_pmids"])) / len(row["gold_pmids"]),
                      "gold_missed": sorted(set(row["gold_pmids"]) - pool)})
    hidden = [r for r in report["gold_quote_visibility"] if any(not p["fully_visible_to_embedding"] for p in r["pieces"])]
    audit = {
        "source_report": str(args.input), "source_report_sha256": hashlib.sha256(args.input.read_bytes()).hexdigest(),
        "audit_script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "all_source_hashes_match": True,
        "source_hash_scope": "unchanged dependencies; archived code hashes are not revalidated", "all_metrics_recomputed": True,
        "n_records": len(report["records"]),
        "n_dense_cosine_top20_equal": sum(r["branches"]["dense"]["ranking"][:20] == r["branches"]["dense_cosine"]["ranking"][:20] for r in report["records"]),
        "n_gold_quote_rows": len(report["gold_quote_visibility"]),
        "n_gold_quote_rows_not_fully_visible": len(hidden),
        "affected_visibility_qids": sorted({r["qid"] for r in hidden}),
        "all_gold_quote_pieces_in_source": all(p["in_source"] for r in report["gold_quote_visibility"] for p in r["pieces"]),
        "union_summary": {"n": len(union), "mean_recall": sum(r["gold_recall"] for r in union) / len(union),
                          "min_candidates": min(r["candidate_count"] for r in union),
                          "max_candidates": max(r["candidate_count"] for r in union),
                          "mean_candidates": sum(r["candidate_count"] for r in union) / len(union)},
        "union_records": union,
    }
    with args.out.open("x", encoding="utf-8") as f:
        json.dump(audit, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(json.dumps({k: v for k, v in audit.items() if k != "union_records"}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
