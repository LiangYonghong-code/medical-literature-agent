"""Offline workflow checks with synthetic text; not real user feedback."""

from copy import deepcopy
import pytest
from streamlit.testing.v1 import AppTest

from src.evaluation.answer_validation import check_answer_evidence
from src.evaluation.citation_check import check_citations
from src.schema import validate_evidence
from src.ui.i18n import t
from src.ui.reading_card import evidence_check, make_reading_card, reading_card_markdown, source_warnings


def fixture():
    evidence, report = validate_evidence([
        {"pmid": "11111111", "title": "Synthetic fixture", "result": "Fixture finding.",
         "evidence_sentence": "Exact sentence.", "limitations": "Fixture limitation."},
        {"pmid": "11111111", "evidence_sentence": "Not in the abstract."},
    ], ["11111111"], {"11111111": "Exact sentence."})
    answer = "Fixture finding (PMID: 11111111)."
    return {"question": "English fixture question?", "answer": answer,
            "answer_status": "answered", "evidence": evidence,
            "limitations": "Overall fixture limitation.",
            "citation_check": check_citations(answer, ["11111111"], ["11111111"]),
            "evidence_validation": report,
            "citation_consistency": check_answer_evidence(answer, evidence, "answered")}


def test_snapshot_does_not_mutate_result_or_follow_later_changes():
    result = fixture()
    before = deepcopy(result)
    card = make_reading_card(result, [1, 0, 1, -1, 99], "My card", "我的笔记")
    assert result == before
    assert [e["index"] for e in card["evidence"]] == [0, 1]
    assert [e["check"] for e in card["evidence"]] == ["verbatim_ok", "verbatim_bad"]
    result["evidence"][0]["evidence_sentence"] = "Changed"
    result["evidence_validation"]["flags"].clear()
    assert card["evidence"][0]["entry"]["evidence_sentence"] == "Exact sentence."
    assert card["checks"]["evidence_validation"]["flags"]


def test_export_retains_failures_sources_limits_and_user_notes():
    card = make_reading_card(fixture(), [1], "A title", "My notes\n```\n# Text")
    text = reading_card_markdown(card)
    assert "Program checks: failed" in text
    assert "Verbatim check: verbatim_bad" in text
    assert "Not in the abstract." in text
    assert "https://pubmed.ncbi.nlm.nih.gov/11111111/" in text
    assert "Overall fixture limitation." in text
    assert "not_verbatim" in text
    assert "````text\nMy notes\n```\n# Text\n````" in text
    assert len(card["evidence"]) == 1
    assert text.encode("utf-8").decode("utf-8") == text


@pytest.mark.parametrize("status", ["insufficient_evidence", None])
def test_empty_evidence_and_parse_failure_are_exportable_without_fake_pass(status):
    result = {"answer": "No usable evidence.", "answer_status": status, "evidence": []}
    if status is None:
        result["parse_error"] = "invalid JSON"
    card = make_reading_card(result, [], "", "Need more sources")
    assert card["validation_status"] == ("failed" if status is None else "not_checked")
    assert "No evidence selected." in reading_card_markdown(card)
    assert "Need more sources" in reading_card_markdown(card)


def test_missing_or_mismatched_row_report_does_not_imply_verbatim_pass():
    result = fixture()
    result["evidence_validation"]["rows"][0]["pmid"] = "22222222"
    assert evidence_check(result, 0) == "verbatim_unknown"
    result.pop("evidence_validation")
    assert evidence_check(result, 0) == "verbatim_unknown"


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_explicit_source_truncation_is_visible_and_survives_snapshot_export(lang):
    result = fixture()
    result["retrieved_articles"] = [{"pmid": "11111111", "abstract":
                                     "Exact sentence. (ABSTRACT TRUNCATED AT 400 WORDS)"}]
    before = deepcopy(result)
    app = AppTest.from_function(main_fixture)
    app.session_state["lang"] = lang
    app.session_state["result"] = result
    app.run(timeout=30)
    assert not app.exception
    assert any("ABSTRACT TRUNCATED AT 400 WORDS" in el.value for el in app.warning)
    card = make_reading_card(result, [0], "Truncated source", "")
    assert card["source_warnings"] == {"11111111": "ABSTRACT TRUNCATED AT 400 WORDS"}
    assert "Source completeness notices" in reading_card_markdown(card)
    assert result == before
    assert card["evidence"][0]["check"] == "verbatim_ok"


def test_old_saved_cards_and_sources_without_markers_remain_supported():
    assert source_warnings({}) == {}
    assert source_warnings({"retrieved_articles": [{"abstract": "Available text."}]}) == {}
    card = make_reading_card(fixture(), [], "Old card", "")
    card.pop("source_warnings")
    assert "Source completeness notices" not in reading_card_markdown(card)


def main_fixture():
    from src.ui.app import main
    main()


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_optional_examples_fill_english_without_running_model(lang):
    from src.ui.app import EXAMPLES
    app = AppTest.from_function(main_fixture)
    app.session_state["lang"] = lang
    app.run()
    for index in (2, 3, 4):
        app.selectbox(key="example_select").select(index).run()
        assert not app.exception
        assert app.text_area(key="question_text").value == EXAMPLES[index]["en"]
        assert "result" not in app.session_state
    assert not any(b.key.startswith("task_") for b in app.button)


def test_legacy_saved_snapshot_survives_new_answer_and_failed_request(monkeypatch):
    from src.ui import app as module
    app = AppTest.from_function(main_fixture)
    app.session_state["result"] = fixture()
    app.session_state["reading_cards"] = [make_reading_card(fixture(), [0], "First card", "我需要进一步核对。")]
    app.run()
    app.checkbox(key="reading_select_0").check()
    app.text_area(key="reading_notes").set_value("我需要进一步核对。")
    app.text_input(key="reading_title").set_value("First card")
    app.run()
    assert not app.exception
    saved = deepcopy(app.session_state["reading_cards"])
    assert len(saved) == 1
    assert saved[0]["notes"] == "我需要进一步核对。"
    assert len(saved[0]["evidence"]) == 1
    assert len(app.get("download_button")) == 1  # Legacy snapshot uses a native download.
    assert app.button(key="reading_download")
    app.run()
    assert not app.exception
    assert app.session_state["reading_cards"] == saved
    assert app.checkbox(key="reading_select_0").value is True
    assert app.text_area(key="reading_notes").value == saved[0]["notes"]
    second = fixture()
    second["question"] = "A different English question?"
    app.session_state["result"] = second
    app.run()
    assert not app.checkbox(key="reading_select_0").value
    assert app.text_area(key="reading_notes").value == ""
    assert app.text_input(key="reading_title").value == second["question"]
    assert app.session_state["reading_cards"] == saved

    def fail(*args):
        raise RuntimeError("Offline fixture failure")

    monkeypatch.setattr(module, "get_pipeline", fail)
    app.text_area(key="question_text").set_value("Another question?")
    app.button(key="ask_question").click().run()
    assert not app.exception
    assert "result" not in app.session_state
    assert app.session_state["reading_cards"] == saved
    assert len(app.get("download_button")) == 1


def test_abstention_without_selection_can_be_downloaded():
    result = fixture()
    result.update(answer="Insufficient evidence.", answer_status="insufficient_evidence",
                  evidence=[], citation_check=check_citations("Insufficient evidence.", [], []),
                  evidence_validation={"n_raw": 0, "n_kept": 0, "rows": [], "flags": []},
                  citation_consistency=check_answer_evidence("Insufficient evidence.", [],
                                                             "insufficient_evidence"))
    app = AppTest.from_function(main_fixture)
    app.session_state["result"] = result
    app.run()
    app.text_area(key="reading_notes").set_value("Find additional sources.")
    app.button(key="reading_download").click().run()
    assert not app.exception
    exported = exported_text(app)
    assert "Program checks: not_applicable" in exported
    assert "No evidence selected." in exported
    assert "Find additional sources." in exported


def exported_text(app):
    import base64
    import re
    html = app.get("html")[0].proto.body
    payload = re.search(r'atob\("([A-Za-z0-9+/=]+)"\)', html).group(1)
    return base64.b64decode(payload).decode("utf-8")


def test_direct_download_uses_latest_notes_and_selection_without_saving():
    app = AppTest.from_function(main_fixture)
    app.session_state["result"] = fixture()
    app.run(timeout=30)
    assert app.button(key="reading_download")
    for notes, index in [("First note α\n中文", 0), ("Revised note β", 1)]:
        app.text_area(key="reading_notes").set_value(notes)
        app.text_input(key="reading_title").set_value("Current export")
        app.checkbox(key=f"reading_select_{index}").check()
        app.button(key="reading_download").click().run()
        assert not app.exception
        exported = exported_text(app)
        assert notes in exported and "Current export" in exported
        assert "Exact sentence." in exported
        assert "Program checks: failed" in exported
        assert "Overall fixture limitation." in exported
        if index == 1:
            assert "Not in the abstract." in exported
        assert "reading_cards" not in app.session_state


def test_download_script_keeps_untrusted_notes_as_data():
    from src.ui.reading_card import reading_card_download_html
    payload = '</script><script>alert("test")</script>\n```\nα'
    card = make_reading_card(fixture(), [0], payload, payload)
    html = reading_card_download_html(card)
    assert payload not in html
    assert html.count("<script>") == 1
    import base64
    import re
    decoded = base64.b64decode(re.search(r'atob\("([A-Za-z0-9+/=]+)"\)', html).group(1)).decode("utf-8")
    assert decoded == reading_card_markdown(card)


def test_unsaved_drafts_restore_after_new_question_and_request_failure(monkeypatch):
    from src.ui import app as module
    calls = []
    monkeypatch.setattr(module, "get_pipeline", lambda *args: object())

    def answer(pipeline, question):
        calls.append(question)
        if question == "Fail?":
            raise RuntimeError("Offline failure")
        return {**fixture(), "question": question}

    monkeypatch.setattr(module, "answer_question", answer)
    app = AppTest.from_function(main_fixture)
    app.session_state["result"] = fixture()
    app.run(timeout=30)
    first_id = app.session_state["reading_result_id"]
    app.text_input(key="reading_title").set_value("Draft one")
    app.text_area(key="reading_notes").set_value("Unsubmitted note one")
    app.checkbox(key="reading_select_1").check()
    app.text_area(key="question_text").set_value("Second question?")
    app.button(key="ask_question").click().run()
    assert not app.exception
    second_id = app.session_state["reading_result_id"]
    assert app.text_area(key="reading_notes").value == ""
    assert not app.checkbox(key="reading_select_1").value
    assert app.session_state["reading_drafts"][first_id]["notes"] == "Unsubmitted note one"
    app.text_area(key="reading_notes").set_value("Unsubmitted note two")
    app.selectbox(key="draft_select").select(first_id).run()
    assert not app.exception
    assert app.text_area(key="reading_notes").value == "Unsubmitted note one"
    assert app.text_input(key="reading_title").value == "Draft one"
    assert app.checkbox(key="reading_select_1").value
    assert calls == ["Second question?"]  # Restoring never regenerates an answer.
    app.text_area(key="reading_notes").set_value("Latest note before failure")
    app.text_area(key="question_text").set_value("Fail?")
    app.button(key="ask_question").click().run()
    assert not app.exception and "result" not in app.session_state
    app.selectbox(key="draft_select").select(first_id).run()
    assert app.text_area(key="reading_notes").value == "Latest note before failure"
    app.selectbox(key="draft_select").select(second_id).run()
    assert app.text_area(key="reading_notes").value == "Unsubmitted note two"
    assert app.session_state["result"]["question"] == "Second question?"
    assert calls == ["Second question?", "Fail?"]
