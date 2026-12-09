"""回答正文、引用与证据的一致性检查。"""

import json

import pytest

from src import pipeline as module
from src.evaluation.answer_validation import validation_status


def run_answer(monkeypatch, answer, evidence, status="answered", raw=None):
    pipe = module.LiteratureQAPipeline.__new__(module.LiteratureQAPipeline)
    pipe.api_key = "unused"
    pipe.corpus_pmids = ["11111111", "22222222", "33333333"]
    pipe.abstract_map = {pmid: "Exact sentence." for pmid in pipe.corpus_pmids}
    pipe.retrieve = lambda question: [
        {"pmid": pmid, "title": "Fixture", "abstract": "Exact sentence."}
        for pmid in pipe.corpus_pmids[:2]
    ]
    output = raw if raw is not None else json.dumps(
        {"answer": answer, "answer_status": status, "evidence": evidence})
    monkeypatch.setattr(module, "call_llm", lambda *args, **kwargs: {
        "raw_output": output, "finish_reason": "stop", "usage": {}})
    return pipe.answer("Offline fixture")


def ev(pmid="11111111", sentence="Exact sentence.", quote="Finding (PMID: 11111111).",
       role="supports"):
    return {"pmid": pmid, "evidence_sentence": sentence,
            "answer_quotes": [quote], "evidence_role": role}


def test_matching_citations_pass_without_rewriting_answer(monkeypatch):
    text = "A finding (PMID: 11111111)."
    result = run_answer(monkeypatch, text, [ev(quote=text)])
    assert result["answer"] == text
    assert result["validation_status"] == "passed"


def test_traceable_body_and_evidence_can_still_mismatch(monkeypatch):
    result = run_answer(monkeypatch, "Finding (PMID: 11111111).", [ev("22222222")])
    assert result["citation_check"]["citation_accuracy"] == 1
    assert result["evidence_validation"]["n_verbatim_ok"] == 1
    assert result["citation_consistency"]["body_without_evidence"] == ["11111111"]
    assert result["validation_status"] == "failed"
    assert result["answer_status"] == "answered"


@pytest.mark.parametrize("pmid", ["33333333", "99999999"])
def test_removed_evidence_leaves_detectable_body_citation(monkeypatch, pmid):
    result = run_answer(monkeypatch, f"Finding (PMID: {pmid}).", [ev(pmid)])
    assert result["evidence"] == []
    assert result["citation_consistency"]["body_without_evidence"] == [pmid]
    assert result["validation_status"] == "failed"
    assert result["evidence_validation"]["flags"][0]["issue"] == "pmid_not_retrieved"


def test_new_unbound_background_evidence_fails_even_with_valid_source(monkeypatch):
    result = run_answer(monkeypatch, "Finding (PMID: 11111111).", [ev(), ev("22222222")])
    assert result["citation_consistency"]["evidence_not_cited"] == ["22222222"]
    assert result["validation_status"] == "failed"
    assert result["claim_bindings"]["flags"][0]["issue"] == "answer_quote_pmid_mismatch"


@pytest.mark.parametrize("status", ["answered", "partially_answered"])
def test_answered_without_citations_or_evidence_fails(monkeypatch, status):
    result = run_answer(monkeypatch, "Unsupported finding.", [], status)
    assert result["citation_consistency"]["missing_body_citations"]
    assert result["citation_consistency"]["missing_evidence"]
    assert result["validation_status"] == "failed"


def test_plain_abstention_is_not_failure_or_false_pass(monkeypatch):
    result = run_answer(monkeypatch, "Insufficient evidence.", [], "insufficient_evidence")
    assert result["validation_status"] == "not_applicable"


def test_abstention_can_include_background_evidence(monkeypatch):
    answer = "Insufficient evidence. The source describes another outcome (PMID: 11111111)."
    quote = "The source describes another outcome (PMID: 11111111)."
    result = run_answer(monkeypatch, answer, [ev(quote=quote, role="background")], "insufficient_evidence")
    assert result["validation_status"] == "passed"
    assert not result["citation_consistency"]["missing_body_citations"]


def test_nonverbatim_row_does_not_taint_same_pmid_other_row(monkeypatch):
    result = run_answer(monkeypatch, "Finding (PMID: 11111111).",
                        [ev("99999999"), ev(), ev(sentence="Invented sentence.")])
    assert result["validation_status"] == "failed"
    assert result["evidence_validation"]["rows"] == [
        {"evidence_index": 0, "pmid": "11111111", "verbatim_ok": True},
        {"evidence_index": 1, "pmid": "11111111", "verbatim_ok": False},
    ]
    assert result["evidence_validation"]["n_verbatim_ok"] == 1


def test_parse_failure_skips_consistency_check(monkeypatch):
    result = run_answer(monkeypatch, "", [], raw="broken json")
    assert result["citation_consistency"] is None
    assert result["validation_status"] == "failed"


def test_missing_reports_never_imply_pass():
    assert validation_status({"answer_status": "answered"}) == "not_checked"


def test_missing_consistency_in_old_output_is_not_checked(monkeypatch):
    result = run_answer(monkeypatch, "Finding (PMID: 11111111).", [ev()])
    del result["citation_consistency"]
    assert validation_status(result) == "not_checked"
