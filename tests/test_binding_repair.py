"""Audited recovery of missing literal links, without changing scientific content."""
from copy import deepcopy
import json

import pytest

from src import binding_repair as module, service
from src.evaluation.answer_validation import check_claim_bindings, check_answer_evidence, validation_status
from src.evaluation.citation_check import check_citations
from src.schema import coerce_answer, parse_structured, validate_evidence


FIRST = "Outcome A improved (PMID: 11111111)."
SECOND = "Outcome B improved (PMID: 11111111)."
THIRD = "Outcome C was unchanged (PMID: 22222222)."
ANSWER = " ".join([FIRST, SECOND, THIRD])


def fixture():
    result = coerce_answer(parse_structured(json.dumps({
        "answer": ANSWER, "answer_status": "answered", "evidence": [
            {"pmid": "11111111", "answer_quotes": [FIRST], "evidence_role": "supports",
             "evidence_sentence": "Outcomes A and B improved."},
            {"pmid": "22222222", "answer_quotes": ["Paraphrased outcome (PMID: 22222222)."],
             "evidence_role": "supports", "evidence_sentence": "Outcome C was unchanged."}]})))
    abstracts = {"11111111": "Outcomes A and B improved.", "22222222": "Outcome C was unchanged."}
    result["evidence"], result["evidence_validation"] = validate_evidence(
        result["evidence"], list(abstracts), abstracts)
    result.update(processing_status="success", parse_error=None,
                  retrieved_articles=[{"pmid": p, "abstract": text} for p, text in abstracts.items()],
                  citation_check=check_citations(ANSWER, list(abstracts), list(abstracts)))
    result["citation_consistency"] = check_answer_evidence(ANSWER, result["evidence"], "answered")
    result["claim_bindings"] = check_claim_bindings(ANSWER, result["evidence"])
    result["validation_status"] = validation_status(result)
    return result


def payload():
    return {"bindings": [{"evidence_index": 0, "answer_quotes": [FIRST, SECOND]},
                         {"evidence_index": 1, "answer_quotes": [THIRD]}]}


def mock_response(monkeypatch, value=None, *, raw=None, reason="stop"):
    calls = []
    def call(prompt, api_key, **kwargs):
        calls.append((prompt, kwargs))
        return {"raw_output": raw if raw is not None else json.dumps(value or payload()),
                "finish_reason": reason, "usage": {"total_tokens": 10}}
    monkeypatch.setattr(module, "call_llm", call)
    return calls


def test_repair_recovers_every_occurrence_and_preserves_answer_and_sources(monkeypatch):
    original = fixture()
    before = deepcopy(original)
    calls = mock_response(monkeypatch)
    fixed = module.repair_claim_bindings(original, "test-only")
    assert original == before
    assert fixed["validation_status"] == "passed"
    assert fixed["claim_bindings"]["unbound_citations"] == []
    assert fixed["claim_bindings"]["semantic_support"] == "not_checked"
    assert fixed["answer"] == before["answer"]
    for old, new in zip(before["evidence"], fixed["evidence"]):
        assert {k: v for k, v in old.items() if k != "answer_quotes"} == {
            k: v for k, v in new.items() if k != "answer_quotes"}
    assert fixed["binding_repair"]["original_claim_bindings"] == before["claim_bindings"]
    assert fixed["binding_repair"]["accepted"]
    assert len(calls) == 1
    assert module.repair_claim_bindings(fixed, "test-only") is fixed
    assert len(calls) == 1


@pytest.mark.parametrize("kind", ["missing_occurrence", "wrong_source", "invented_quote"])
def test_failed_candidate_preserves_original_errors_and_is_not_retried(monkeypatch, kind):
    reply = payload()
    if kind == "missing_occurrence": reply["bindings"][0]["answer_quotes"] = [FIRST]
    if kind == "wrong_source": reply["bindings"][1]["answer_quotes"] = [SECOND]
    if kind == "invented_quote": reply["bindings"][1]["answer_quotes"] = ["Invented (PMID: 22222222)."]
    calls = mock_response(monkeypatch, reply)
    original = fixture()
    fixed = module.repair_claim_bindings(original, "test-only")
    assert fixed["validation_status"] == "failed"
    assert fixed["claim_bindings"] == original["claim_bindings"]
    assert fixed["evidence"] == original["evidence"]
    assert not fixed["binding_repair"]["accepted"]
    assert module.repair_claim_bindings(fixed, "test-only") is fixed
    assert len(calls) == 1


@pytest.mark.parametrize("raw,reason", [
    ("broken", "stop"), (json.dumps(payload()), "length"),
    (json.dumps({**payload(), "answer": "Rewritten"}), "stop"),
    (json.dumps({"bindings": []}), "stop"),
    (json.dumps({"bindings": [payload()["bindings"][0]] * 2}), "stop"),
    (json.dumps({"bindings": [{"evidence_index": True, "answer_quotes": [FIRST]},
                              payload()["bindings"][1]]}), "stop"),
])
def test_invalid_response_never_replaces_original(monkeypatch, raw, reason):
    calls = mock_response(monkeypatch, raw=raw, reason=reason)
    original = fixture()
    fixed = module.repair_claim_bindings(original, "test-only")
    assert fixed["binding_repair"]["status"] == "invalid_response"
    assert fixed["evidence"] == original["evidence"]
    assert fixed["validation_status"] == "failed" and len(calls) == 1


def test_timeout_preserves_original_result(monkeypatch):
    def fail(*args, **kwargs): raise TimeoutError("fixture")
    monkeypatch.setattr(module, "call_llm", fail)
    original = fixture()
    fixed = module.repair_claim_bindings(original, "test-only")
    assert fixed["answer"] == original["answer"]
    assert fixed["validation_status"] == "failed"
    assert fixed["binding_repair"]["status"] == "api_error"


@pytest.mark.parametrize("kind", ["passed", "source_error", "missing_source_report",
                                 "foreign_pmid", "invalid_role", "missing_evidence"])
def test_other_states_do_not_trigger_repair(monkeypatch, kind):
    original = fixture()
    if kind == "passed": original["claim_bindings"]["status"] = "passed"
    if kind == "source_error": original["evidence_validation"]["flags"] = [{"issue": "not_verbatim"}]
    if kind == "missing_source_report": original.pop("evidence_validation")
    if kind == "foreign_pmid": original["citation_check"]["fabricated"] = ["99999999"]
    if kind == "invalid_role": original["evidence"][0]["evidence_role"] = ""
    if kind == "missing_evidence": original["citation_consistency"]["status"] = "failed"
    calls = mock_response(monkeypatch)
    assert module.repair_claim_bindings(original, "test-only") is original
    assert calls == []


def test_service_applies_repair_and_export_keeps_audit(monkeypatch):
    from src.ui.reading_card import make_reading_card
    calls = mock_response(monkeypatch)
    class Pipeline:
        api_key = "test-only"
        def answer(self, question, qid=None): return fixture()
        def retrieve(self, *args): raise AssertionError("Must use original retrieval")
    fixed = service.answer_question(Pipeline(), "Fixture")
    card = make_reading_card(fixed, [0, 1], "Fixture", "Notes")
    assert fixed["validation_status"] == "passed"
    assert card["checks"]["binding_repair"]["accepted"]
    assert card["checks"]["binding_repair"]["original_answer_quotes"]
    assert "prompt" not in card["checks"]["binding_repair"]
    assert len(calls) == 1


def test_ui_discloses_repair_without_claiming_scientific_verification(monkeypatch):
    from streamlit.testing.v1 import AppTest
    from src.ui.i18n import t
    mock_response(monkeypatch)
    fixed = module.repair_claim_bindings(fixture(), "test-only")
    def render(result):
        from src.ui.app import _render_validation
        _render_validation(result, "en")
    app = AppTest.from_function(render, args=(fixed,)).run(timeout=30)
    assert not app.exception and not app.error
    assert t("en", "binding_repaired") in [x.value for x in app.caption]
