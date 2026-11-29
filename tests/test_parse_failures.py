"""Offline regression: no API, embedding download, or sealed test-set access."""
import json
from pathlib import Path

import pytest

from src import pipeline as module
from src.schema import parse_structured
from src.evaluation.metrics import evaluate


def fake_pipeline(monkeypatch, responses):
    pipe = module.LiteratureQAPipeline.__new__(module.LiteratureQAPipeline)
    pipe.api_key = "unused"
    pipe.corpus_pmids = ["123"]
    pipe.abstract_map = {"123": "Evidence."}
    pipe.retrieve = lambda question: [{"pmid": "123", "title": "T", "abstract": "Evidence."}]
    calls = []
    def fake_call(*args, **kwargs):
        calls.append(kwargs)
        raw, reason = responses[len(calls) - 1]
        return {"raw_output": raw, "finish_reason": reason, "usage": {"total_tokens": 10}}
    monkeypatch.setattr(module, "call_llm", fake_call)
    return pipe, calls


GOOD = json.dumps({"answer": "Supported (PMID: 123)", "answer_status": "answered",
                   "evidence": [{"pmid": "123", "dose": 1000,
                                 "evidence_sentence": "Evidence."}]})


def test_retry_recovers_numeric_dose(monkeypatch):
    pipe, calls = fake_pipeline(monkeypatch, [('{"answer":', "length"), (GOOD, "stop")])
    out = pipe.answer("question")
    assert len(calls) == 2
    assert out["processing_status"] == "success"
    assert out["parse_error"] is None
    assert out["evidence"][0]["dose"] == "1000"
    assert out["attempts"][0]["error_type"] == "truncated_output"


def test_exhausted_retry_is_not_answered_or_abstention(monkeypatch):
    pipe, calls = fake_pipeline(monkeypatch, [('broken', "stop"), ('broken', "stop")])
    out = pipe.answer("question", qid="Q")
    assert len(calls) == 2
    assert out["processing_status"] == "parse_failed"
    assert out["answer_status"] is None
    assert out["evidence"] == []
    assert out["answer"] != "broken"
    report = evaluate([{"qid": "Q", "should_abstain": "0"}], {"Q": out}, ["123"])
    assert report["summary"]["processing"]["n_failed"] == 1
    assert report["summary"]["abstention"]["n"] == 0


def test_valid_answer_no_retry(monkeypatch):
    pipe, calls = fake_pipeline(monkeypatch, [(GOOD, "stop")])
    assert pipe.answer("question")["answer_status"] == "answered"
    assert len(calls) == 1


@pytest.mark.parametrize("raw", ['{}', '{"answer":"ok"}',
    '{"answer":"ok","answer_status":"garbage"}'])
def test_missing_or_invalid_status_fails(raw):
    with pytest.raises(ValueError):
        parse_structured(raw)


@pytest.mark.parametrize("dose", [True, [], {}])
def test_invalid_dose_not_silently_stringified(dose):
    data = json.loads(GOOD)
    data["evidence"][0]["dose"] = dose
    with pytest.raises(ValueError):
        parse_structured(json.dumps(data))


def test_saved_dev_failures_replay():
    path = Path(__file__).resolve().parents[1] / "data/eval/system_outputs_dev.jsonl"
    if not path.exists():
        pytest.skip("Historical dev outputs not available")
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
    failures = {r["qid"]: r for r in rows if r.get("parse_error")}
    assert set(failures) == {"Q04", "Q11", "Q16", "Q34", "Q40", "Q42", "Q52"}
    for qid, row in failures.items():
        if qid in {"Q40", "Q52"}:
            parsed = parse_structured(row["answer"])
            assert parsed.evidence
        else:
            with pytest.raises(ValueError):
                parse_structured(row["answer"])
