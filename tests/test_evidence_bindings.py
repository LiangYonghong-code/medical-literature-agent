"""回答引用与原文证据的绑定及旧格式兼容。"""

import json

import pytest

from src.evaluation.answer_validation import check_claim_bindings, validation_status
from src.schema import coerce_answer, parse_structured, validate_evidence
from test_answer_validation import ev, run_answer


def test_each_occurrence_of_same_pmid_requires_its_own_answer_binding(monkeypatch):
    first = "Outcome A improved (PMID: 11111111)."
    second = "Outcome B improved (PMID: 11111111)."
    answer = first + " " + second
    result = run_answer(monkeypatch, answer, [ev(quote=first)])
    assert result["citation_consistency"]["status"] == "passed"
    assert result["validation_status"] == "failed"
    assert result["claim_bindings"]["unbound_citations"] == [{
        "pmid": "11111111", "start": answer.rindex("11111111"),
        "end": answer.rindex("11111111") + 8}]
    entry = ev(quote=first)
    entry["answer_quotes"].append(second)
    repaired = run_answer(monkeypatch, answer, [entry])
    assert repaired["validation_status"] == "passed"
    assert len(repaired["claim_bindings"]["rows"][0]["bindings"]) == 2


@pytest.mark.parametrize("quote,role,issue", [
    ("A paraphrased finding (PMID: 11111111).", "supports", "answer_quote_not_found"),
    ("(PMID: 11111111)", "supports", "answer_quote_without_claim"),
    ("", "supports", "empty_answer_quote"),
    ("Finding (PMID: 11111111).", "unproven", "invalid_evidence_role"),
])
def test_bad_answer_anchor_is_visible_without_rewriting_the_answer(monkeypatch, quote, role, issue):
    answer = "Finding (PMID: 11111111)."
    result = run_answer(monkeypatch, answer, [ev(quote=quote, role=role)])
    assert result["answer"] == answer
    assert result["validation_status"] == "failed"
    assert issue in result["claim_bindings"]["rows"][0]["issues"]


def test_wrong_citation_cannot_bind_to_another_valid_source(monkeypatch):
    answer = "Finding A (PMID: 11111111). Finding B (PMID: 22222222)."
    result = run_answer(monkeypatch, answer, [
        ev(quote="Finding B (PMID: 22222222)."),
        ev("22222222", quote="Finding A (PMID: 11111111).")])
    assert result["citation_consistency"]["status"] == "passed"
    assert result["validation_status"] == "failed"
    assert all(row["issues"] == ["answer_quote_pmid_mismatch"]
               for row in result["claim_bindings"]["rows"])


def test_joint_sources_and_multiple_excerpts_can_bind_one_claim(monkeypatch):
    answer = "Outcome A differs across sources (PMIDs: 11111111, 22222222)."
    result = run_answer(monkeypatch, answer, [
        ev(quote=answer), ev("22222222", quote=answer, role="contradicts"),
        ev(quote=answer)])
    assert result["validation_status"] == "passed"
    assert [row["evidence_id"] for row in result["claim_bindings"]["rows"]] == ["E1", "E2", "E3"]
    for row in result["claim_bindings"]["rows"]:
        span = row["bindings"][0]
        assert answer[span["start"]:span["end"]] == answer


def test_ambiguous_repeated_passage_is_not_silently_bound_to_first_occurrence():
    quote = "Finding (PMID: 11111111)."
    report = check_claim_bindings(quote + " " + quote, [ev(quote=quote)])
    assert report["rows"][0]["issues"] == ["ambiguous_answer_quote"]
    assert len(report["unbound_citations"]) == 2


def test_contiguous_multisentence_quote_records_original_source_offsets():
    abstract = "Intro. Group A improved.\n\nThis effect was limited to adults. End."
    quote = "Group A improved. This effect was limited to adults."
    entries, report = validate_evidence([ev(sentence=quote)], ["11111111"], {"11111111": abstract})
    assert report["n_verbatim_ok"] == 1
    span = entries[0]["source_span"]
    assert abstract[span["start"]:span["end"]] == "Group A improved.\n\nThis effect was limited to adults."
    _, invalid = validate_evidence([ev(sentence="Group A improved. ... End.")],
                                  ["11111111"], {"11111111": abstract})
    assert invalid["flags"][0]["issue"] == "not_verbatim"
    # 跨句引用不能省略中间的章节标题。
    _, missing_heading = validate_evidence([ev(sentence="Outcome A. Outcome B.")],
        ["11111111"], {"11111111": "Outcome A.\nREVIEWER'S CONCLUSIONS: Outcome B."})
    assert missing_heading["n_verbatim_ok"] == 0


def test_removed_source_does_not_renumber_evidence_ids_or_bindings(monkeypatch):
    answer = "Finding (PMID: 11111111)."
    result = run_answer(monkeypatch, answer, [ev("99999999"), ev()])
    assert result["evidence"][0]["evidence_id"] == "E2"
    assert result["claim_bindings"]["rows"][0]["evidence_id"] == "E2"
    assert result["claim_bindings"]["rows"][0]["evidence_index"] == 0
    assert result["validation_status"] == "failed"  # 被移除的来源仍记为校验失败。


def test_legacy_summary_is_readable_but_never_becomes_a_claim_binding(monkeypatch):
    answer = "Finding (PMID: 11111111)."
    old = {"pmid": "11111111", "result": "Legacy summary.", "evidence_sentence": "Exact sentence."}
    parsed = parse_structured(json.dumps({"answer": answer, "answer_status": "answered", "evidence": [old]}))
    assert coerce_answer(parsed, legacy=True)["evidence"][0]["result"] == "Legacy summary."
    result = run_answer(monkeypatch, answer, [old])
    assert "result" not in result["evidence"][0]
    assert result["evidence"][0]["answer_quotes"] == []
    assert result["validation_status"] == "failed"
    valid = run_answer(monkeypatch, answer, [ev()])
    del valid["claim_bindings"]
    assert validation_status(valid) == "not_checked"


def test_mechanical_binding_never_claims_semantic_support(monkeypatch):
    # 文本位置匹配不代表证据支持结论。
    result = run_answer(monkeypatch, "Unrelated claim (PMID: 11111111).",
                        [ev(quote="Unrelated claim (PMID: 11111111).")])
    assert result["validation_status"] == "passed"
    assert result["claim_bindings"]["semantic_support"] == "not_checked"
