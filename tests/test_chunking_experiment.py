"""Splitter integrity with a small offset-aware tokenizer; real BGE checks run offline."""
import re
import pytest
from src.retrieval.chunking_experiment import chunk_article


def tokenizer(text, add_special_tokens=True, **kwargs):
    offsets = [(m.start(), m.end()) for m in re.finditer(r"\w+|[^\w\s]", text)]
    return {"input_ids": list(range(len(offsets) + (2 if add_special_tokens else 0))),
            "offset_mapping": offsets}


def article(text, pmid="fixture"):
    return {"pmid": pmid, "title": "Title", "abstract": text}


@pytest.mark.parametrize("strategy", ["token", "sentence"])
def test_short_and_empty_abstracts_are_preserved(strategy):
    for text in ("", "A short abstract."):
        chunks = chunk_article(article(text), tokenizer, strategy=strategy,
                               model_limit=30, chunk_limit=15, overlap=3)
        assert len(chunks) == 1 and chunks[0]["text"] == "Title " + text
        assert chunks[0]["boundary"] == "unchanged"


@pytest.mark.parametrize("strategy", ["token", "sentence"])
def test_long_abstract_has_bounded_inputs_and_exact_gapless_source_spans(strategy):
    text = "\n" + "First sentence has no benefit. Second sentence reports 0.29 versus 0.94.\n" * 8
    chunks = chunk_article(article(text), tokenizer, strategy=strategy,
                           model_limit=30, chunk_limit=22, overlap=5)
    assert len(chunks) > 1
    covered = set()
    for c in chunks:
        assert c["text"] == "Title " + text[c["start_char"]:c["end_char"]]
        assert c["token_count"] <= 22 and c["pmid"] == "fixture"
        covered.update(range(c["start_char"], c["end_char"]))
    assert covered == set(range(len(text)))
    assert len({c["chunk_id"] for c in chunks}) == len(chunks)


def test_sentence_strategy_preserves_a_fact_and_uses_token_fallback_for_long_sentence():
    text = "No benefit was established. " * 12
    chunks = chunk_article(article(text), tokenizer, strategy="sentence",
                           model_limit=30, chunk_limit=18, overlap=5)
    assert all(c["boundary"] in {"sentence", "document_end"} for c in chunks)
    assert all(c["text"].strip().endswith(".") for c in chunks)
    giant = chunk_article(article("word " * 100), tokenizer, strategy="sentence",
                          model_limit=30, chunk_limit=18, overlap=5)
    assert any(c["boundary"] == "long_sentence_token_fallback" for c in giant)
    assert giant[-1]["end_char"] == len("word " * 100)


@pytest.mark.parametrize("kwargs", [
    {"strategy": "unknown"}, {"strategy": "token", "overlap": -1},
    {"strategy": "token", "chunk_limit": 513},
])
def test_invalid_configuration_is_rejected(kwargs):
    with pytest.raises(ValueError):
        chunk_article(article("word " * 600), tokenizer, **kwargs)


def test_title_that_exhausts_budget_is_not_silently_truncated():
    data = article("word " * 50)
    data["title"] = "long " * 25
    with pytest.raises(ValueError, match="Title"):
        chunk_article(data, tokenizer, strategy="token", model_limit=30,
                      chunk_limit=20, overlap=4)
