"""Library isolation and switching; synthetic metadata and no model/network calls."""
from copy import deepcopy
import hashlib
import json

import pytest
from streamlit.testing.v1 import AppTest

from src.library import DEFAULT_LIBRARY_ID, DEFAULT_PATH, personal_library, library_manifest
from src.ui import app as module
from src.ui.reading_card import make_reading_card, reading_card_markdown
from src.schema import coerce_answer, parse_structured


def report(pmid="123"):
    return {"requested": [pmid], "no_abstract": [], "not_found": [],
            "articles": [{"pmid": pmid, "title": "Synthetic aspirin paper",
                          "abstract": "Exact aspirin fixture sentence."}]}


def entry():
    from src.ui.app import main
    main()


def open_app():
    app = AppTest.from_function(entry).run(timeout=30)
    assert not app.exception
    return app


def import_library(app, name="My papers", pmid="123"):
    app.text_input(key="library_name").set_value(name)
    app.text_area(key="pmid_input").set_value(pmid)
    app.button(key="import_pmids").click().run(timeout=30)
    assert not app.exception
    return app.session_state["library_id"]


@pytest.fixture
def fake_services(monkeypatch):
    pipelines, questions = [], []
    monkeypatch.setattr(module, "import_identifiers", lambda text: report(text.strip()))

    class Pipeline:
        def __init__(self, articles):
            self.articles = deepcopy(articles)

    def create(**kwargs):
        pipe = Pipeline(kwargs["articles"])
        pipelines.append(pipe)
        return pipe

    def answer(pipe, question):
        questions.append((pipe, question))
        pmid = pipe.articles[0]["pmid"]
        return {"question": question, "answer": f"Fixture (PMID: {pmid}).",
                "answer_status": "answered", "evidence": [{"pmid": pmid,
                "evidence_sentence": pipe.articles[0]["abstract"]}]}

    monkeypatch.setattr(module, "create_pipeline", create)
    monkeypatch.setattr(module, "answer_question", answer)
    monkeypatch.setattr(module, "get_pipeline", lambda *args: Pipeline(report("456")["articles"]))
    return pipelines, questions


def ask(app, question):
    app.text_area(key="question_text").set_value(question)
    app.button(key="ask_question").click().run(timeout=30)
    assert not app.exception


def test_two_sessions_never_share_personal_libraries_pipelines_or_notes(fake_services):
    before = hashlib.sha256(DEFAULT_PATH.read_bytes()).hexdigest()
    first, second = open_app(), open_app()
    a = import_library(first)
    assert list(second.session_state["libraries"]) == [DEFAULT_LIBRARY_ID]
    b = import_library(second)
    assert a != b
    assert a not in second.session_state["libraries"] and b not in first.session_state["libraries"]
    ask(first, "Same question?")
    first.text_area(key="reading_notes").set_value("Private first-session note").run()
    first_id = first.session_state["reading_result_id"]
    ask(second, "Same question?")
    assert second.text_area(key="reading_notes").value == ""
    assert first_id not in second.session_state["reading_drafts"]
    pipelines, _ = fake_services
    assert len(pipelines) == 2 and pipelines[0] is not pipelines[1]
    ask(first, "Another question in the same library?")
    assert len(pipelines) == 2  # Per-session active pipeline is reused.
    assert hashlib.sha256(DEFAULT_PATH.read_bytes()).hexdigest() == before


def test_switching_libraries_restores_the_right_answer_draft_and_export(fake_services):
    app = open_app()
    ask(app, "Demo question?")
    app.text_area(key="reading_notes").set_value("Demo note").run()
    imported = import_library(app, "Aspirin papers")
    assert "result" not in app.session_state
    assert not any(el.key == "example_select" for el in app.selectbox)
    assert not any(el.key == "draft_select" for el in app.selectbox)
    ask(app, "Aspirin question?")
    app.checkbox(key="reading_select_0").check()
    app.text_input(key="reading_title").set_value("My aspirin card")
    app.text_area(key="reading_notes").set_value("Unsubmitted aspirin note")
    app.selectbox(key="library_select").select(DEFAULT_LIBRARY_ID).run()
    assert not app.exception
    assert app.session_state["result"]["question"] == "Demo question?"
    assert app.text_area(key="reading_notes").value == "Demo note"
    app.selectbox(key="library_select").select(imported).run()
    assert not app.exception
    assert app.session_state["result"]["question"] == "Aspirin question?"
    assert app.text_area(key="reading_notes").value == "Unsubmitted aspirin note"
    assert app.checkbox(key="reading_select_0").value
    result = app.session_state["result"]
    card = make_reading_card(result, [0], "My aspirin card", "Unsubmitted aspirin note")
    exported = reading_card_markdown(card)
    assert "Aspirin papers" in exported and "1 abstracts" in exported
    assert result["library"]["version"] in exported
    assert "50 fixed paracetamol" not in exported
    assert card["library"]["pmids"] == ["123"]


def test_failed_or_empty_import_preserves_current_library_and_answer(fake_services, monkeypatch):
    app = open_app()
    ask(app, "Demo question?")
    app.text_area(key="reading_notes").set_value("Keep this note").run()
    for response in [None, {"requested": ["123"], "articles": [], "no_abstract": ["123"], "not_found": []}]:
        def fetch(text):
            if response is None:
                raise module.PubMedImportError("Offline timeout")
            return response
        monkeypatch.setattr(module, "import_identifiers", fetch)
        import_library(app)
        assert app.session_state["library_id"] == DEFAULT_LIBRARY_ID
        assert len(app.session_state["libraries"]) == 1
        assert app.session_state["result"]["question"] == "Demo question?"
        assert app.text_area(key="reading_notes").value == "Keep this note"
        assert app.error


def test_partial_import_and_duplicate_names_remain_switchable(fake_services, monkeypatch):
    partial = report()
    partial.update(no_abstract=["456"], not_found=["789"], requested=["123", "456", "789"])
    monkeypatch.setattr(module, "import_identifiers", lambda _: partial)
    app = open_app()
    first = import_library(app, "Shared name")
    second = import_library(app, "Shared name")
    assert app.session_state["libraries"][first]["name"] == "Shared name"
    assert app.session_state["libraries"][second]["name"] == "Shared name (2)"
    assert any("456" in el.value for el in app.warning)
    assert any("789" in el.value for el in app.warning)
    assert app.session_state["libraries"][second]["abstract_count"] == 1


def test_foreign_library_id_is_rejected_before_changing_session(monkeypatch):
    state = {"libraries": {DEFAULT_LIBRARY_ID: {}}, "library_id": DEFAULT_LIBRARY_ID,
             "result": {"answer": "Keep me"}}
    monkeypatch.setattr(module.st, "session_state", state)
    before = deepcopy(state)
    with pytest.raises(ValueError, match="not available"):
        module._activate_library("another-session-library")
    assert state == before


def test_doi_import_failure_preserves_draft_and_partial_import_shows_unmatched(fake_services, monkeypatch):
    app = open_app()
    ask(app, "Keep the demo answer?")
    app.text_area(key="reading_notes").set_value("Keep my latest note").run()
    missing = {"requested": [], "articles": [], "no_abstract": [], "not_found": [],
               "unmatched_dois": ["10.1234/missing"], "doi_matches": {"10.1234/missing": []}}
    monkeypatch.setattr(module, "import_identifiers", lambda _: missing)
    import_library(app, pmid="10.1234/missing")
    assert app.session_state["library_id"] == DEFAULT_LIBRARY_ID
    assert app.text_area(key="reading_notes").value == "Keep my latest note"
    assert any("No exact DOI match" in el.value for el in app.warning)
    partial = {**report(), "unmatched_dois": ["10.1234/missing"],
               "doi_matches": {"10.1234/fixture": ["123"], "10.1234/missing": []}}
    monkeypatch.setattr(module, "import_identifiers", lambda _: partial)
    library_id = import_library(app, "DOI papers", "10.1234/fixture\n10.1234/missing")
    assert library_id != DEFAULT_LIBRARY_ID
    assert any("No exact DOI match" in el.value for el in app.warning)
    ask(app, "Question about DOI papers?")
    assert app.session_state["result"]["library"]["doi_matches"]["10.1234/fixture"] == ["123"]


def test_library_snapshot_copies_input_and_compound_is_not_assumed():
    original = report()
    lib = personal_library("Aspirin", original)
    original["articles"][0]["abstract"] = "Changed"
    assert lib["articles"][0]["abstract"] == "Exact aspirin fixture sentence."
    metadata = library_manifest(lib)
    assert "articles" not in metadata
    parsed = coerce_answer(parse_structured(json.dumps({"answer": "No claim.", "answer_status": "insufficient_evidence"})))
    assert parsed["compound"] == ""
