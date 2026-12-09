"""回答流程中的检索快照与证据来源。"""
import json
import pytest
from src import pipeline as module
from src import service

@pytest.mark.parametrize("aliases", [False, True])
def test_english_retrieval_and_answer_share_one_snapshot(monkeypatch, aliases):
    pipe = module.LiteratureQAPipeline.__new__(module.LiteratureQAPipeline)
    pipe.api_key = "unused"
    pipe.alias_expansion = aliases
    pipe.corpus_pmids = ["11111111"]
    pipe.abstract_map = {"11111111": "Stale cached text must not be used for validation."}
    question = "What is the mechanism of paracetamol overdose causing liver injury?"
    retrieved_queries, prompts = [], []
    articles = [{"pmid": "11111111", "title": "Fixture", "year": 2018, "abstract": "Exact sentence."}]
    def retrieve(query):
        retrieved_queries.append(query)
        return articles
    def completion(prompt, *args, **kwargs):
        prompts.append(prompt)
        return {"raw_output": json.dumps({"answer": "Finding (PMID: 11111111).",
            "answer_status": "answered", "question_type": "mechanism",
            "evidence": [{"pmid": "11111111", "title": "Wrong paper", "year": "2099",
            "answer_quotes": ["Finding (PMID: 11111111)."], "evidence_role": "supports",
            "evidence_sentence": "Exact sentence."}]}), "finish_reason": "stop", "usage": {}}
    pipe.retrieve = retrieve
    monkeypatch.setattr(module, "call_llm", completion)
    result = service.answer_question(pipe, question)
    assert len(prompts) == 1
    assert retrieved_queries == [question]
    assert "Exact sentence." in prompts[0]
    assert question in prompts[0]
    assert result["question_type"] == "mechanism"
    assert result["evidence"][0]["title"] == "Fixture"
    assert result["evidence"][0]["year"] == "2018"
    assert result["question"] == question
    assert result["retrieval_queries"] == module.retrieval_queries(question, aliases=aliases)
    assert result["retrieval_merge"] == ("best_rank" if aliases else "single_query")
    assert result["retrieval_query"] == "\n".join(result["retrieval_queries"])
    assert result["retrieved_articles"][0]["pmid"] == result["retrieved_pmids"][0]
    assert result["validation_status"] == "passed"
    assert result["schema_version"] == 2
    assert result["generation_prompt"] == prompts[0]
    assert result["attempts"][0]["prompt"] == prompts[0]
    assert "result" not in result["evidence"][0]
    span = result["evidence"][0]["source_span"]
    assert articles[0]["abstract"][span["start"]:span["end"]] == "Exact sentence."

