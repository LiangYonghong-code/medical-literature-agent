"""分块检索、文献去重和索引隔离。"""
import json
import re

import numpy as np
import pytest

from src import pipeline as module
from src import service


class FakeModel:
    max_seq_length = 512
    equal_long = False

    def __init__(self, *args, **kwargs):
        self.encoded_batches = []

    @staticmethod
    def tokenizer(text, add_special_tokens=True, **kwargs):
        offsets = [(m.start(), m.end()) for m in re.finditer(r"\w+|[^\w\s]", text)]
        return {"input_ids": list(range(len(offsets) + (2 if add_special_tokens else 0))),
                "offset_mapping": offsets}

    def encode(self, texts, **kwargs):
        self.encoded_batches.append(list(texts))
        values = []
        for text in texts:
            if text.startswith("Long "):
                value = 0.1 if "TARGET" in text and not self.equal_long else 0.2
            elif text.startswith("Short"):
                value = float(text[5])
            else:
                value = 0.0
            values.append([value, 0.0])
        return np.array(values, dtype=np.float32)


@pytest.fixture
def corpus(tmp_path, monkeypatch):
    data = [{"pmid": "11111111", "title": "Long",
             "abstract": "Earlier background has no target information. " * 100 +
                         "TARGET evidence occurs at the end."}]
    data += [{"pmid": str(22222220 + i), "title": f"Short{i}", "abstract": f"Short observation {i}."}
             for i in range(1, 6)]
    path = tmp_path / "articles.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.setattr(module, "load_embedding_model", lambda *args, **kwargs: FakeModel())
    return path, data


def make(corpus, **kwargs):
    return module.LiteratureQAPipeline(articles_path=corpus[0], api_key="offline", **kwargs)


@pytest.mark.parametrize("mode", ["dense", "hybrid", "bm25"])
def test_default_indexes_chunks_but_returns_distinct_full_documents(corpus, mode):
    pipe = make(corpus, retrieval_mode=mode)
    if mode == "bm25":
        assert pipe.index is None and pipe.model is None
        assert pipe.retrieval_config["chunking_strategy"] == "none"
        assert pipe.retrieval_config["chunk_count"] == 0
    else:
        assert pipe.retrieval_config["chunking_strategy"] == "sentence"
        assert pipe.retrieval_config["chunk_limit"] == 512
        assert pipe.retrieval_config["chunk_overlap"] == 64
        assert pipe.index.ntotal == len(pipe.chunks) > len(pipe.articles)
        assert pipe.article_chunk_counts[0] > 1
        assert all(c["token_count"] <= 512 for c in pipe.chunks)
    docs = pipe.retrieve("probe", k=5, expand=False)
    assert len(docs) == len({d["pmid"] for d in docs}) == 5
    for doc in docs:
        assert doc["abstract"] == next(a["abstract"] for a in corpus[1] if a["pmid"] == doc["pmid"])
    if mode == "bm25":
        assert all(d["best_chunk"] is None and d["dense_score"] is None for d in docs)
    else:
        assert docs[0]["pmid"] == "11111111"
        assert docs[0]["distance"] == pytest.approx(0.01)
        winner = docs[0]["best_chunk"]
        assert winner["start_char"] > 0
        assert "TARGET" in docs[0]["abstract"][winner["start_char"]:winner["end_char"]]


def test_bm25_keeps_full_document_statistics(corpus):
    sentence = make(corpus)
    baseline = make(corpus, chunking_strategy="none")
    assert sentence.bm25.get_scores("TARGET observation") == baseline.bm25.get_scores("TARGET observation")
    assert baseline.index.ntotal == len(baseline.articles)
    assert all(d["best_chunk"] is None for d in baseline.retrieve("probe"))


def test_chunk_distance_ties_use_source_order(corpus, monkeypatch):
    monkeypatch.setattr(FakeModel, "equal_long", True)
    pipe = make(corpus, retrieval_mode="dense")
    assert pipe.retrieve("probe")[0]["best_chunk"]["chunk_id"] == "11111111:0"


def test_alias_merge_still_has_unique_articles_and_matching_chunk_metadata(corpus):
    pipe = make(corpus, alias_expansion=True)
    docs = pipe.retrieve("What does paracetamol do?")
    assert len(docs) == len({d["pmid"] for d in docs}) == 5
    assert all(len(d["query_ranks"]) == 2 for d in docs)
    assert all(d["best_chunk"]["chunk_id"].startswith(str(d["pmid"]) + ":") for d in docs)


def test_answer_and_service_keep_full_abstract_and_chunk_provenance(corpus, monkeypatch):
    pipe = service.create_pipeline(articles_path=corpus[0], api_key="offline")
    prompts = []
    def completion(prompt, *args, **kwargs):
        prompts.append(prompt)
        return {"raw_output": json.dumps({"answer": "Finding (PMID: 11111111).", "answer_status": "answered",
            "evidence": [{"pmid": "11111111", "evidence_sentence": "TARGET evidence occurs at the end."}]}),
            "finish_reason": "stop", "usage": {}}
    monkeypatch.setattr(module, "call_llm", completion)
    result = service.answer_question(pipe, "probe")
    assert len(prompts) == 1  # 只调用一次模型生成回答。
    assert corpus[1][0]["abstract"] in prompts[0]
    assert result["retrieval_config"]["generation_context"] == "full_abstract"
    assert result["retrieved_articles"][0]["abstract"] == corpus[1][0]["abstract"]
    assert result["retrieved_articles"][0]["best_chunk"]["start_char"] > 0
    assert result["retrieved_articles"][0]["chunk_count"] > 1
    assert pipe.model.encoded_batches[0] == [c["text"] for c in pipe.chunks]


@pytest.mark.parametrize("options", [
    {"chunking_strategy": "unknown"}, {"chunk_overlap": -1},
    {"chunk_overlap": 512}, {"chunk_limit": 513},
])
def test_invalid_chunk_configuration_is_rejected(corpus, options):
    with pytest.raises(ValueError):
        make(corpus, **options)


@pytest.mark.parametrize("empty", [False, True])
def test_empty_or_duplicate_corpus_is_rejected(corpus, empty):
    path, data = corpus
    path.write_text(json.dumps([] if empty else [data[0], data[0]]), encoding="utf-8")
    with pytest.raises(ValueError, match="unique PMIDs"):
        make(corpus)


def test_ui_cache_separates_chunk_configurations(monkeypatch):
    from src.ui import app
    calls = []
    shared_model = FakeModel()
    monkeypatch.setattr(app, "get_embedding_model", lambda model_name: shared_model)
    monkeypatch.setattr(app, "create_pipeline", lambda **kwargs: calls.append(kwargs) or dict(kwargs))
    app.get_pipeline.clear()
    try:
        first = app.get_pipeline("hybrid", 5, "sentence", 512, 64)
        assert app.get_pipeline("hybrid", 5, "sentence", 512, 64) is first
        app.get_pipeline("hybrid", 5, "none", 512, 64)
        assert len(calls) == 2
        assert calls[0]["chunk_limit"] == 512 and calls[1]["chunking_strategy"] == "none"
        assert all(call["embedding_model"] is shared_model for call in calls)
    finally:
        app.get_pipeline.clear()


def test_personal_articles_are_in_memory_isolated_and_used_for_retrieval(monkeypatch, tmp_path):
    monkeypatch.setattr(module, "load_embedding_model", lambda *args, **kwargs: FakeModel())
    articles = [{"pmid": "123", "title": "Aspirin fixture",
                 "abstract": "Aspirin fixture observation in adults."}]
    first = module.LiteratureQAPipeline(articles=articles,
        articles_path=tmp_path / "does-not-exist.json", api_key="offline")
    second = module.LiteratureQAPipeline(articles=articles, api_key="offline")
    articles[0]["abstract"] = "Modified caller content"
    first.articles[0]["title"] = "Modified first pipeline"
    assert second.articles[0]["title"] == "Aspirin fixture"
    assert first.abstract_map["123"] == "Aspirin fixture observation in adults."
    docs = second.retrieve("What was observed with aspirin?")
    assert [a["pmid"] for a in docs] == ["123"]
    prompt = module.build_structured_prompt("What was observed with aspirin?", docs)
    assert "paracetamol" not in prompt.lower()
    assert "Aspirin fixture observation in adults." in prompt


def test_shared_encoder_keeps_personal_indexes_and_corpora_separate(monkeypatch):
    def reject_load(*args, **kwargs):
        pytest.fail("An explicitly supplied encoder must not be loaded again")
    monkeypatch.setattr(module, "load_embedding_model", reject_load)
    shared = FakeModel()
    first = module.LiteratureQAPipeline(embedding_model=shared, articles=[
        {"pmid": "123", "title": "First library", "abstract": "Aspirin finding."}])
    second = module.LiteratureQAPipeline(embedding_model=shared, articles=[
        {"pmid": "456", "title": "Second library", "abstract": "Ibuprofen finding."}])
    assert first.model is second.model is shared
    assert first.index is not second.index
    assert first.bm25 is not second.bm25
    assert first.api_key is None and second.api_key is None
    assert [a["pmid"] for a in first.retrieve("finding")] == ["123"]
    assert [a["pmid"] for a in second.retrieve("finding")] == ["456"]


@pytest.mark.parametrize("k", [0, -1, 1.5, True])
def test_invalid_retrieval_count_is_rejected(corpus, k):
    with pytest.raises(ValueError, match="positive integer"):
        make(corpus, k=k)
    pipe = make(corpus)
    with pytest.raises(ValueError, match="positive integer"):
        pipe.retrieve("probe", k=k)
