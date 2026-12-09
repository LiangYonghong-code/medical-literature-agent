"""服务层的参数传递与来源信息保留。"""

from src import service


class FakePipeline:
    def answer(self, question, qid=None):
        return {"question": question, "qid": qid, "answer_status": "answered",
                "answer": "Fixture finding (PMID: 12345678).",
                "retrieved_articles": self._articles()}

    def retrieve(self, question, k=None, expand=True):
        raise AssertionError("Service must not run retrieval a second time")

    def _articles(self):
        return [{
            "pmid": 12345678,  # 用整数 PMID 检查字符串转换。
            "title": "Fake title",
            "abstract": "Fake abstract",
            "year": "2025",
            "journal": "Fixture journal",
            "doi": "10.1234/fixture",
            "fused_score": 0.5,
            "dense_score": -0.1,
            "bm25_score": 2.0,
            "distance": 0.1,
            "retrieval_source": "hybrid",
        }]


def test_answer_question_adds_latency_and_retrieved_articles():
    out = service.answer_question(FakePipeline(), "q", qid="Q01")

    assert out["qid"] == "Q01"
    assert isinstance(out["latency_s"], float)
    assert "distance" not in out["retrieved_articles"][0]

    article = out["retrieved_articles"][0]
    assert article["pmid"] == "12345678"
    assert article["abstract"] == "Fake abstract"
    assert isinstance(article["fused_score"], float)


def test_answer_question_can_skip_retrieved_articles():
    out = service.answer_question(FakePipeline(), "q", include_retrieved=False)
    assert "retrieved_articles" not in out


def test_service_preserves_source_metadata_for_both_export_formats():
    from io import BytesIO
    from docx import Document
    from src.ui.reading_card import make_reading_card, reading_card_markdown
    from src.ui.word_reading_card import reading_card_docx

    result = service.answer_question(FakePipeline(), "Fixture question")
    card = make_reading_card(result, [], "Fixture card", "")
    assert card["sources"] == [{"pmid": "12345678", "title": "Fake title",
                                "year": "2025", "journal": "Fixture journal",
                                "doi": "10.1234/fixture"}]
    markdown = reading_card_markdown(card)
    word = "\n".join(p.text for p in Document(BytesIO(reading_card_docx(card))).paragraphs)
    for value in ("2025", "Fixture journal", "10.1234/fixture"):
        assert value in markdown and value in word


def test_create_pipeline_forwards_settings(monkeypatch):
    captured = {}

    class FakeConstructor:
        def __init__(self, **kwargs):
            captured.update(kwargs)

    monkeypatch.setattr(service, "LiteratureQAPipeline", FakeConstructor)
    service.create_pipeline(retrieval_mode="dense", k=3, alias_expansion=True)

    assert captured["retrieval_mode"] == "dense"
    assert captured["k"] == 3
    assert captured["alpha"] == service.DEFAULT_ALPHA
    assert captured["alias_expansion"] is True
