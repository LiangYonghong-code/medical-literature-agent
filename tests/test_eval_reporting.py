import csv
import json
import sys
from types import ModuleType

from scripts import generate_eval_outputs, run_eval
from src.evaluation.metrics import evaluate


def test_report_exposes_failed_checks_and_unknown_retrieval(capsys):
    outputs = {
        "Q1": {"answer": "Finding (PMID: 1111).", "retrieved_pmids": ["1111"],
               "evidence_validation": {"n_raw": 1, "n_kept": 1, "n_verbatim_ok": 0,
                                       "flags": [{"issue": "not_verbatim"}]},
               "claim_bindings": {"status": "failed"}},
        "Q2": {"processing_status": "retrieval_error", "retrieval_status": "failed",
               "answer_status": None, "retrieved_pmids": []},
    }
    summary = evaluate([{"qid": qid, "gold_pmids": "1111"} for qid in outputs],
                       outputs, ["1111"])["summary"]
    run_eval.print_report(summary)
    text = capsys.readouterr().out
    assert "[原文核验] 题目通过=0/1 (0.0%)" in text
    assert "[回答绑定] 题目通过=0/1 (0.0%)" in text
    assert "证据通过=0/1 (0.0%)" in text
    assert "失败 qid: Q1" in text
    assert "retrieval_error: 1 (Q2)" in text
    assert "检索结果未知（不计入上述分母）: Q2" in text


def test_batch_classifies_errors_and_keeps_returned_retrieval(monkeypatch, tmp_path, capsys):
    class RetrievalError(RuntimeError):
        pass

    class Pipeline:
        def answer(self, question, qid=None):
            if qid == "Q01":
                raise RetrievalError("retrieval failed")
            if qid == "Q02":
                raise ValueError("unexpected internal error")
            return {
                "qid": qid, "answer": "The request could not be completed.",
                "answer_status": None, "processing_status": "api_error",
                "retrieval_status": "success", "retrieved_pmids": ["1111"],
                "citation_check": {"n_cited": 0, "valid": [], "citation_accuracy": None},
            }

    fake_pipeline = ModuleType("src.pipeline")
    fake_pipeline.LiteratureQAPipeline = Pipeline
    fake_pipeline.RetrievalError = RetrievalError
    monkeypatch.setitem(sys.modules, "src.pipeline", fake_pipeline)
    gold, output = tmp_path / "gold.csv", tmp_path / "outputs.jsonl"
    with gold.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=["qid", "question_en"])
        writer.writeheader()
        writer.writerows({"qid": qid, "question_en": "Fixture question"}
                         for qid in ("Q01", "Q02", "Q03"))
    monkeypatch.setattr(sys, "argv", ["generate_eval_outputs.py", "--all",
                                      "--gold", str(gold), "--out", str(output)])
    assert generate_eval_outputs.main() == 0
    rows = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
    assert [row["processing_status"] for row in rows] == ["retrieval_error", "internal_error", "api_error"]
    assert [row["retrieval_status"] for row in rows] == ["failed", "unknown", "success"]
    assert rows[2]["retrieved_pmids"] == ["1111"]
    assert rows[0]["parse_error"] is None
    assert rows[1]["compound"] == ""
    assert "运行异常 3 道" in capsys.readouterr().out
