from src.evaluation.metrics import (
    abstention_result,
    evaluate,
    field_aligned_prf,
    exact_match,
    retrieval_metrics,
    set_prf,
    species_match,
    split_list,
)


def test_retrieval_metrics_basic():
    r = retrieval_metrics(["111", "222"], ["999", "222", "111"])
    assert r["hit"] is True
    assert r["recall"] == 1.0
    assert r["mrr"] == 0.5  # 第一个命中在 rank 2


def test_retrieval_metrics_miss_and_empty_gold():
    r = retrieval_metrics(["111"], ["999"])
    assert r["hit"] is False
    assert r["recall"] == 0.0
    assert r["mrr"] == 0.0

    empty = retrieval_metrics([], ["111"])
    assert empty["hit"] is None
    assert empty["recall"] is None


def test_abstention_categories():
    assert abstention_result("1", "insufficient_evidence")["category"] == "tp"
    assert abstention_result("0", "insufficient_evidence")["category"] == "fp"
    assert abstention_result("1", "answered")["category"] == "fn"
    assert abstention_result("0", "answered")["category"] == "tn"


def test_set_prf_exact_and_partial():
    r = set_prf({"Human Adults", "RCT"}, {"human adults"})
    assert r["tp"] == 1 and r["fn"] == 1 and r["fp"] == 0
    assert r["exact"] is False

    r2 = set_prf({"RCT"}, {"rct"})
    assert r2["exact"] is True
    assert r2["f1"] == 1.0


def test_split_list_ignores_empty():
    assert split_list("a; b ; ;c") == ["a", "b", "c"]
    assert split_list("") == []


def test_evaluate_end_to_end():
    gold_rows = [
        {
            "qid": "Q01", "should_abstain": "0", "gold_pmids": "1111;2222",
            "gold_study_type": "narrative_review", "gold_species_population": "human adults",
            "gold_result_direction": "increase",
        },
        {
            "qid": "Q02", "should_abstain": "1", "gold_pmids": "",
            "gold_study_type": "", "gold_species_population": "", "gold_result_direction": "",
        },
    ]
    outputs = {
        "Q01": {
            "answer": "A (PMID: 1111). B (PMID: 4444).",
            "answer_status": "answered",
            "retrieved_pmids": ["1111", "3333"],
            "evidence": [
                {"pmid": "1111", "study_type": "narrative_review",
                 "species_or_population": "human adults", "result_direction": "increase"},
                {"pmid": "2222", "study_type": "narrative_review",
                 "species_or_population": "human adults", "result_direction": "increase"},
            ],
        },
        # Q02 缺失 -> 记入 missing_outputs
    }
    result = evaluate(gold_rows, outputs, corpus_pmids=["1111", "2222", "3333"])
    s = result["summary"]
    assert s["n_evaluated"] == 1
    assert s["missing_outputs"] == ["Q02"]
    assert s["retrieval"]["hit_rate"] == 1.0
    assert s["citation"]["n_cited"] == 2
    assert s["citation"]["fabricated"] == 1
    assert s["citation"]["citation_accuracy"] == 0.5
    assert s["abstention"]["accuracy"] == 1.0  # 只算了已评测的 Q01
    assert s["fields"]["gold_study_type"]["exact_match_rate"] == 1.0


def test_field_aligned_prf_ignores_extra_pmid():
    # 模型多引一篇 9999（正确但不在 gold），不该扣 precision（按 PMID 对齐）
    r = field_aligned_prf(
        ["1111"], ["narrative_review"],
        [
            {"pmid": "1111", "study_type": "narrative_review"},
            {"pmid": "9999", "study_type": "RCT"},
        ],
        "study_type", exact_match,
    )
    assert r["tp"] == 1 and r["fn"] == 0 and r["fp"] == 0
    assert r["exact"] is True


def test_field_aligned_prf_missing_gold_pmid():
    # gold 指定 1111+2222，但模型只给 1111 -> fn=1
    r = field_aligned_prf(
        ["1111", "2222"], ["narrative_review"],
        [{"pmid": "1111", "study_type": "narrative_review"}],
        "study_type", exact_match,
    )
    assert r["tp"] == 1 and r["fn"] == 1 and r["fp"] == 0
    assert r["exact"] is False


def test_species_match_soft_granularity():
    assert species_match("human adults", "human adults with moderate to severe pain") is True
    assert species_match("human", "human adults and children") is True
    assert species_match("human and rodents", "human") is False  # 缺 rodents
    assert species_match("not_reported", "human") is False
    assert species_match("not_reported", "not_reported") is True
