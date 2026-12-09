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
import pytest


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


@pytest.mark.parametrize("evidence", [[], [{"pmid": "1111", "study_type": "in_vitro"}]])
def test_field_f1_is_zero_for_missed_or_wrong_predictions(evidence):
    score = field_aligned_prf(["1111"], ["RCT"], evidence, "study_type", exact_match)
    assert score["recall"] == 0.0
    assert score["f1"] == 0.0
    result = evaluate(
        [{"qid": "Q1", "gold_pmids": "1111", "gold_study_type": "RCT"}],
        {"Q1": {"retrieved_pmids": ["1111"], "evidence": evidence}}, ["1111"])
    assert result["summary"]["fields"]["gold_study_type"]["f1"] == 0.0
    assert result["summary"]["fields"]["gold_result_direction"]["f1"] is None


def test_program_checks_count_failures_unknown_and_abstention_separately():
    outputs = {
        "pass": {
            "evidence_validation": {"n_raw": 2, "n_kept": 2, "n_verbatim_ok": 2, "flags": []},
            "claim_bindings": {"status": "passed"},
        },
        "fail": {
            "evidence_validation": {"n_raw": 2, "n_kept": 1, "n_verbatim_ok": 0,
                                    "flags": [{"issue": "pmid_not_retrieved"}]},
            "claim_bindings": {"status": "failed"},
        },
        "old": {"validation_status": "passed"},
        "abstain": {
            "answer_status": "insufficient_evidence",
            "evidence_validation": {"n_raw": 0, "n_kept": 0, "n_verbatim_ok": 0, "flags": []},
            "claim_bindings": {"status": "not_applicable"},
        },
        "api": {
            "processing_status": "api_error", "answer_status": None,
            "evidence_validation": {"n_raw": 0, "n_kept": 0, "n_verbatim_ok": 0, "flags": []},
        },
    }
    result = evaluate([{"qid": qid} for qid in outputs], outputs, [])
    checks = result["summary"]["program_checks"]
    for key in ("verbatim", "claim_bindings"):
        report = checks[key]
        assert report["n_outputs"] == 5
        assert report["n_checked"] == 2
        assert report["pass_rate"] == 0.5
        assert report["n_not_applicable"] == 1
        assert report["failed_qids"] == ["fail"]
        assert report["not_checked_qids"] == ["old", "api"]
    assert checks["verbatim"]["n_raw"] == 4
    assert checks["verbatim"]["n_kept"] == 3
    assert checks["verbatim"]["n_verbatim_ok"] == 2
    assert checks["verbatim"]["evidence_pass_rate"] == 0.5
    assert result["per_question"]["old"]["program_checks"]["claim_bindings"] == "not_checked"


def test_unchecked_program_reports_have_no_pass_rate():
    result = evaluate([{"qid": "old"}], {"old": {}}, [])
    for report in result["summary"]["program_checks"].values():
        assert report["n_checked"] == 0
        assert report["pass_rate"] is None


def test_generation_failures_preserve_retrieval_and_unknown_is_not_a_miss():
    outputs = {
        "api_after_retrieval": {"processing_status": "api_error", "retrieval_status": "success",
                                "retrieved_pmids": ["1111"], "answer_status": None},
        "known_empty": {"processing_status": "api_error", "retrieval_status": "success",
                        "retrieved_pmids": [], "answer_status": None},
        "old_api": {"processing_status": "api_error", "retrieved_pmids": [], "answer_status": None},
        "retrieval_failure": {"processing_status": "retrieval_error", "retrieval_status": "failed",
                              "retrieved_pmids": [], "answer_status": None},
        "internal_failure": {"processing_status": "internal_error", "retrieval_status": "unknown",
                             "retrieved_pmids": [], "answer_status": None},
        "parse_failure": {"processing_status": "parse_failed", "parse_error": "bad json",
                          "retrieved_pmids": ["1111"], "answer_status": None},
    }
    result = evaluate([{"qid": qid, "gold_pmids": "1111"} for qid in outputs], outputs, ["1111"])
    summary = result["summary"]
    assert summary["retrieval"]["n"] == 3
    assert summary["retrieval"]["mean_recall"] == pytest.approx(2 / 3)
    assert summary["retrieval"]["unknown_qids"] == ["old_api", "retrieval_failure", "internal_failure"]
    assert summary["processing"]["n_failed"] == 6
    assert summary["processing"]["failures_by_status"] == {
        "api_error": ["api_after_retrieval", "known_empty", "old_api"],
        "retrieval_error": ["retrieval_failure"], "internal_error": ["internal_failure"],
        "parse_failed": ["parse_failure"],
    }
    assert summary["abstention"]["n"] == 0
    assert result["per_question"]["retrieval_failure"]["retrieval"] is None


def test_successful_empty_retrieval_remains_a_miss():
    result = evaluate([{"qid": "Q", "gold_pmids": "1111"}],
                      {"Q": {"retrieved_pmids": []}}, ["1111"])
    assert result["summary"]["retrieval"]["n"] == 1
    assert result["summary"]["retrieval"]["mean_recall"] == 0
