"""src/schema.py 的纯函数单测：解析、归一化、证据句逐字回查。"""

import json

from src.schema import (
    coerce_answer,
    extract_json_text,
    normalize_direction,
    normalize_study_type,
    parse_structured,
    validate_evidence,
)


def test_extract_json_text_strips_fences():
    raw = "```json\n{\"answer\": \"hi\"}\n```"
    assert extract_json_text(raw) == "{\"answer\": \"hi\"}"


def test_extract_json_text_with_prose_around():
    raw = "Here you go:\n{\"a\": 1}\nHope it helps."
    assert extract_json_text(raw) == "{\"a\": 1}"


def test_normalize_study_type_synonyms():
    assert normalize_study_type("systematic review") == "systematic_review"
    assert normalize_study_type("Randomized Controlled Trial") == "RCT"
    assert normalize_study_type("not reported") == "not_reported"
    assert normalize_study_type("") == "not_reported"


def test_normalize_direction_synonyms():
    assert normalize_direction("no difference") == "no_difference"
    assert normalize_direction("mixed") == "mixed"
    assert normalize_direction("N/A") == "not_reported"


def test_parse_and_coerce_structured():
    raw = """```json
    {
      "answer": "Paracetamol is ... (PMID: 12345678)",
      "answer_status": "answered",
      "question_type": "safety",
      "confidence": "medium",
      "evidence": [
        {
          "pmid": "12345678",
          "title": "T",
          "study_type": "systematic review",
          "species_or_population": "human adults",
          "result_direction": "decrease",
          "endpoint": "ALT",
          "result": "lower",
          "evidence_sentence": "exact words"
        }
      ]
    }
    ```"""
    parsed = parse_structured(raw)
    out = coerce_answer(parsed)
    assert out["answer_status"] == "answered"
    assert out["confidence"] == "medium"
    assert out["evidence"][0]["study_type"] == "systematic_review"
    assert out["evidence"][0]["result_direction"] == "decrease"


def test_validate_evidence_keeps_verbatim_drops_bad_pmid():
    evidence = [
        {"pmid": "111", "evidence_sentence": "exact sentence here"},
        {"pmid": "222", "evidence_sentence": "not in abstract"},
        {"pmid": "999", "evidence_sentence": "whatever"},  # 不在检索结果
    ]
    abstract_map = {"111": "this abstract has the exact sentence here", "222": "something else"}
    clean, report = validate_evidence(evidence, ["111", "222"], abstract_map)
    assert len(clean) == 2  # 999 被丢弃
    assert report["n_verbatim_ok"] == 1
    issues = {f["issue"] for f in report["flags"]}
    assert "not_verbatim" in issues
    assert "pmid_not_retrieved" in issues


def test_common_llm_type_variants_are_coerced():
    """模型常把 year/pmid 写成数字、把未知字符串字段写成 null。"""
    data = {
        "answer": "x (PMID: 12345678)",
        "answer_status": "Answered",
        "question_type": "Safety",
        "confidence": None,
        "evidence": [{
            "pmid": 12345678,
            "year": 2019,
            "title": None,
            "study_type": None,
            "species_or_population": None,
            "endpoint": None,
            "result": None,
            "evidence_sentence": None,
        }],
    }
    out = coerce_answer(parse_structured(json.dumps(data)))
    ev = out["evidence"][0]
    assert ev["pmid"] == "12345678"
    assert ev["year"] == "2019"
    assert ev["title"] == ""
    assert ev["study_type"] == "not_reported"
    assert ev["result_direction"] == "not_reported"
    assert out["question_type"] == "safety"
    assert out["confidence"] == "low"
    assert out["answer_status"] == "answered"


def test_null_evidence_and_contradictory_become_empty_lists():
    raw = json.dumps({
        "answer": "no data",
        "answer_status": "insufficient_evidence",
        "evidence": None,
        "contradictory_evidence": None,
    })
    out = coerce_answer(parse_structured(raw))
    assert out["evidence"] == []
    assert out["contradictory_evidence"] == []
