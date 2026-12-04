"""服务层单测：不加载模型、不调用 API。"""

from src import service


class FakePipeline:
    def answer(self, question, qid=None):
        return {"question": question, "qid": qid, "answer_status": "answered",
                "retrieved_articles": self._articles()}

    def retrieve(self, question, k=None, expand=True):
        raise AssertionError("Service must not run retrieval a second time")

    def _articles(self):
        return [{
            "pmid": 12345678,  # 故意给 int，检查 _slim_article 会转成字符串
            "title": "Fake title",
            "abstract": "Fake abstract",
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
