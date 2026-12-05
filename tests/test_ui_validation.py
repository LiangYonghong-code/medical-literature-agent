"""Render real Streamlit components using fixtures, without model/API calls."""

import pytest
from pathlib import Path
from streamlit.testing.v1 import AppTest

from src.evaluation.answer_validation import check_answer_evidence
from src.evaluation.citation_check import check_citations
from src.schema import validate_evidence
from src.ui.i18n import t


def test_app_entry_point_still_initializes_without_model_call():
    path = Path(__file__).resolve().parents[1] / "src/ui/app.py"
    app = AppTest.from_file(str(path)).run(timeout=30)
    assert not app.exception
    assert app.button(key="ask_question").label == t("en", "ask_button")


def render_fixture(result, lang):
    from src.ui.app import render_result
    render_result(result, lang)


def result_fixture(answer="Finding (PMID: 11111111).", evidence=None, status="answered"):
    if evidence is None:
        evidence = [{"pmid": "11111111", "evidence_sentence": "Exact sentence."}]
    retrieved = ["11111111", "22222222"]
    clean, report = validate_evidence(evidence, retrieved,
                                      {pmid: "Exact sentence." for pmid in retrieved})
    return {
        "answer": answer, "answer_status": status, "evidence": clean,
        "retrieved_pmids": retrieved,
        "citation_check": check_citations(answer, retrieved, retrieved),
        "evidence_validation": report,
        "citation_consistency": check_answer_evidence(answer, clean, status),
    }


def render(result, lang):
    app = AppTest.from_function(render_fixture, args=(result, lang)).run(timeout=30)
    assert not app.exception
    return app


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_mismatch_is_visible_above_answer_without_green_success(lang):
    result = result_fixture(evidence=[{"pmid": "22222222", "evidence_sentence": "Exact sentence."}])
    app = render(result, lang)
    assert app.error[0].value == t(lang, "validation_failed")
    assert "11111111" in app.error[1].value
    assert not app.success
    elements = list(app.main)
    error_position = next(i for i, el in enumerate(elements) if el.type == "error")
    answer_position = next(i for i, el in enumerate(elements)
                           if el.type == "subheader" and el.value == t(lang, "section_answer"))
    assert error_position < answer_position


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_same_pmid_rows_have_independent_visible_results(lang):
    result = result_fixture(evidence=[
        {"pmid": "11111111", "evidence_sentence": "Exact sentence."},
        {"pmid": "11111111", "evidence_sentence": "Invented sentence."},
    ])
    app = render(result, lang)
    assert app.dataframe[0].value[t(lang, "col_verbatim")].tolist() == [
        t(lang, "verbatim_ok"), t(lang, "verbatim_bad")]
    assert not app.success


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_normal_abstention_has_no_false_all_pass_message(lang):
    app = render(result_fixture("Insufficient evidence.", [], "insufficient_evidence"), lang)
    assert not app.error
    assert not app.success
    assert t(lang, "validation_not_applicable") in [el.value for el in app.info]
    assert t(lang, "evidence_flags_none") not in [el.value for el in app.caption]
    assert app.metric[1].value == "—"


def test_answered_without_evidence_is_explicit_failure():
    app = render(result_fixture("Unsupported finding.", []), "zh")
    assert t("zh", "missing_supporting_evidence") in [el.value for el in app.error]
    assert not app.success
    assert t("zh", "evidence_flags_none") not in [el.value for el in app.caption]


def test_removed_evidence_is_reported_and_body_is_preserved():
    result = result_fixture("Finding (PMID: 99999999).", [
        {"pmid": "99999999", "evidence_sentence": "Exact sentence."}])
    app = render(result, "zh")
    assert any("99999999" in el.value for el in app.error)
    assert any("99999999" in el.value for el in app.markdown)
    assert any(t("zh", "issue_pmid_not_retrieved") in el.value for el in app.warning)
    assert not app.success


def test_matching_answer_shows_limited_program_pass():
    app = render(result_fixture(), "zh")
    assert not app.error
    assert app.success[0].value == t("zh", "validation_passed")
    assert t("zh", "validation_scope") in [el.value for el in app.caption]


def test_extra_background_evidence_is_only_warning():
    result = result_fixture(evidence=[
        {"pmid": "11111111", "evidence_sentence": "Exact sentence."},
        {"pmid": "22222222", "evidence_sentence": "Exact sentence."},
    ])
    app = render(result, "zh")
    assert not app.error
    assert not app.success
    assert any("22222222" in el.value for el in app.warning)


def test_old_results_with_missing_reports_never_show_pass():
    result = result_fixture()
    for key in ("citation_consistency", "evidence_validation", "citation_check"):
        del result[key]
    app = render(result, "zh")
    assert not app.success
    assert t("zh", "validation_not_checked") in [el.value for el in app.warning]
    assert app.dataframe[0].value[t("zh", "col_verbatim")].tolist() == [t("zh", "verbatim_unknown")]
    assert t("zh", "evidence_flags_none") not in [el.value for el in app.caption]


def test_parse_failure_does_not_show_evidence_pass():
    result = result_fixture("Output could not be parsed.", [], None)
    result.update(parse_error="invalid JSON", processing_status="parse_failed",
                  citation_consistency=None)
    app = render(result, "en")
    assert not app.success
    assert t("en", "validation_failed") in [el.value for el in app.error]
    assert t("en", "evidence_flags_none") not in [el.value for el in app.caption]



def run_main_fixture():
    from src.ui.app import main
    main()


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_example_selection_uses_english_question(lang):
    from src.ui.app import EXAMPLES
    app = AppTest.from_function(run_main_fixture)
    app.session_state["lang"] = lang
    app.run()
    app.selectbox(key="example_select").select(0).run()
    assert not app.exception
    assert app.text_area(key="question_text").value == EXAMPLES[0]["en"]
    # Old sessions may still contain a language preference; the page is now English.
    assert app.text_area(key="question_text").label == t("en", "question_label")


@pytest.mark.parametrize("lang", ["zh", "en"])
@pytest.mark.parametrize("strategy", ["sentence", "none"])
def test_source_context_remains_available_without_retrieval_list(lang, strategy):
    result = result_fixture()
    result.update(retrieval_config={"chunking_strategy": strategy, "retrieval_mode": "hybrid"},
                  retrieved_articles=[{"pmid": "11111111", "title": "Fixture",
                                       "abstract": "Full original abstract including the ending."}])
    app = render(result, lang)
    assert t(lang, "section_retrieval") not in [el.value for el in app.subheader]
    assert t(lang, "retrieval_chunk_hint") not in [el.value for el in app.caption]
    assert len(app.dataframe) == 1  # Only structured evidence, no retrieval scores.
    assert any("Full original abstract including the ending." in el.value for el in app.markdown)


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_query_debug_and_raw_results_are_not_shown(lang):
    result = result_fixture()
    queries = ["What does paracetamol do?", "What does acetaminophen do?"]
    result.update(retrieval_queries=queries, retrieval_query="\n".join(queries),
                  retrieval_merge="best_rank", retrieved_articles=[{
                      "pmid": "11111111", "title": "Fixture", "abstract": "Exact sentence."}])
    app = render(result, lang)
    assert not app.exception
    assert not set(queries).intersection(el.value for el in app.code)
    assert not app.json
    assert not any(el.label in {t(lang, "query_details"), t(lang, "section_raw")}
                   for el in app.expander)


@pytest.mark.parametrize("lang", ["zh", "en"])
def test_model_failure_clears_previous_answer(monkeypatch, lang):
    from src.ui import app as module
    class FailingPipeline:
        def answer(self, *args, **kwargs):
            raise RuntimeError("Service unavailable")
    monkeypatch.setattr(module, "get_pipeline", lambda *args: FailingPipeline())
    app = AppTest.from_function(run_main_fixture)
    app.session_state["lang"] = lang
    app.session_state["result"] = result_fixture("Previous answer to a different question.")
    app.session_state["result_config"] = {"mode": "hybrid", "k": 5}
    app.run()
    app.text_area(key="question_text").set_value("What is the mechanism of paracetamol hepatotoxicity?")
    app.button(key="ask_question").click().run()
    assert not app.exception
    assert t("en", "answer_error", err="Service unavailable") in [
        el.value for el in app.error]
    assert not any("Previous answer" in el.value for el in app.markdown)
    assert "result" not in app.session_state


def test_simple_home_and_default_retrieval_ignore_old_sidebar_values(monkeypatch):
    from src.ui import app as module
    calls = []

    def pipeline(*args):
        calls.append(args)
        return object()

    def answer(pipeline, question):
        return {**result_fixture(), "question": question}

    monkeypatch.setattr(module, "get_pipeline", pipeline)
    monkeypatch.setattr(module, "answer_question", answer)
    app = AppTest.from_function(run_main_fixture)
    app.session_state["lang"] = "en"
    app.session_state["top_k"] = 8
    app.session_state["retrieval_mode"] = "bm25"
    app.run(timeout=30)
    assert not app.exception
    assert not app.radio
    assert not app.sidebar.children
    assert [b.key for b in app.button] == ["import_pmids", "ask_question"]
    assert [s.key for s in app.selectbox] == ["library_select", "example_select"]
    assert not app.subheader  # No empty card library on first visit.
    assert not calls
    app.text_area(key="question_text").set_value("Original question?")
    app.button(key="ask_question").click().run()
    assert not app.exception
    assert calls == [(module.DEFAULT_RETRIEVAL_MODE, module.DEFAULT_K,
                      module.DEFAULT_CHUNKING_STRATEGY,
                      module.DEFAULT_CHUNK_LIMIT, module.DEFAULT_CHUNK_OVERLAP)]
    for key in ("section_evidence", "section_limitations", "reading_editor"):
        panel = next(el for el in app.expander if el.label == t("en", key))
        assert not panel.proto.expanded
    app.text_area(key="question_text").set_value("Unsubmitted draft?").run()
    assert "Original question?" in [el.value for el in app.main.markdown]
    assert not any(el.key == "question_text" for el in app.main.text_area)
    assert app.sidebar.text_area(key="question_text").value == "Unsubmitted draft?"
    assert app.main.expander[-1].label == t("en", "section_limitations")
    assert len(calls) == 1
