"""文献问答页面，管理文献库、问题历史和阅读卡草稿。

激活项目 Python 环境后，在项目根目录运行：
    python -m streamlit run src/ui/app.py

检索与回答生成由 src/service.py 调用 src/pipeline.py 完成。
"""

from __future__ import annotations

import re
import hashlib
import json
import logging
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd
import streamlit as st

from src.service import (answer_question, create_pipeline, DEFAULT_CHUNKING_STRATEGY,
                         DEFAULT_CHUNK_LIMIT, DEFAULT_CHUNK_OVERLAP,
                         DEFAULT_RETRIEVAL_MODE, DEFAULT_K, DEFAULT_MODEL)
from src.pipeline import RetrievalError
from src.retrieval.embeddings import load_embedding_model
from src.evaluation.answer_validation import validation_status
from src.ui.reading_card import binding_check
from src.ui.i18n import t
from src.ui.competition import render_competition_credit
from src.library import (DEFAULT_LIBRARY_ID, MAX_PERSONAL_LIBRARIES, default_library,
                         personal_library, library_manifest)
from src.pubmed import import_identifiers, PubMedImportError
from src.ui.reading_card import (evidence_check, make_reading_card,
                                 reading_card_download_html, source_warnings)

logger = logging.getLogger(__name__)

# 示例问题取自 gold set（dev 子集），含一道应拒答题 Q18，便于演示拒答行为。
EXAMPLES = [
    {
        "qid": "Q01",
        "en": "What is the recommended antidote for paracetamol overdose and how soon should it be given?",
    },
    {
        "qid": "Q04",
        "en": "How is the risk of hepatotoxicity stratified after a paracetamol overdose?",
    },
    {
        "qid": "Q14",
        "en": "What is the mechanism by which paracetamol overdose causes liver injury?",
    },
    {
        "qid": "Q53",
        "en": "What should anesthesiologists know about perioperative paracetamol use?",
    },
    {
        "qid": "Q18",
        "en": "What are the limitations of case-control studies linking paracetamol to liver injury?",
    },
]

_PMID_RE = re.compile(r"PMID\s*[:：]?\s*([1-9]\d{0,8})\b", re.IGNORECASE)


def _ensure_libraries() -> None:
    if "libraries" not in st.session_state:
        st.session_state["libraries"] = {DEFAULT_LIBRARY_ID: default_library()}
        st.session_state["library_id"] = DEFAULT_LIBRARY_ID
        st.session_state["library_select"] = DEFAULT_LIBRARY_ID


def _active_library() -> dict:
    return st.session_state["libraries"][st.session_state["library_id"]]


def _activate_library(library_id: str) -> None:
    # Never resolve a client-supplied ID outside this session's registry.
    if library_id not in st.session_state["libraries"]:
        raise ValueError("This library is not available in your session.")
    if library_id == st.session_state["library_id"]:
        return
    _capture_reading_draft()
    for key in ("result", "reading_result_id", "reading_active_result", "request_error",
                "request_failure"):
        st.session_state.pop(key, None)
    st.session_state["library_id"] = library_id
    st.session_state["library_select"] = library_id
    st.session_state["example_select"] = None
    st.session_state["draft_select"] = None
    result = st.session_state.get("library_last_result", {}).get(library_id)
    st.session_state["question_text"] = result.get("question", "") if result else ""
    if result:
        st.session_state["result"] = result


def _on_library_change() -> None:
    _activate_library(st.session_state["library_select"])


def _render_library_manager() -> None:
    library = _active_library()
    libraries = st.session_state["libraries"]
    st.caption(f"Current library: {library['name']} · {library['abstract_count']} abstracts")
    with st.expander("Add or switch papers", expanded=False):
        st.selectbox("Current library", options=list(libraries),
                     format_func=lambda key: libraries[key]["name"],
                     key="library_select", on_change=_on_library_change)
        with st.form("pubmed_import"):
            st.text_input("Library name (optional)", key="library_name", max_chars=80)
            pmids = st.text_area("Paste PMIDs or DOIs", key="pmid_input", height=90, max_chars=5000,
                                 placeholder="36906586\n10.1038/s41392-023-01377-9")
            st.caption("One identifier per line; doi.org links also work. Up to 50 identifiers per import and 5 libraries per session. Only PubMed abstracts are imported; identifiers are sent to NCBI.")
            imported = st.form_submit_button("Import papers", key="import_pmids")
        if imported:
            if len(st.session_state["libraries"]) - 1 >= MAX_PERSONAL_LIBRARIES:
                st.warning("This session already has 5 personal libraries. You can still switch between them.")
            else:
                report = None
                try:
                    with st.spinner("Fetching PubMed abstracts…"):
                        report = import_identifiers(pmids)
                    new_library = personal_library(st.session_state.get("library_name", ""), report)
                except (PubMedImportError, ValueError) as exc:
                    st.error(str(exc))
                    if report:
                        _render_import_report(report)
                else:
                    base_name = new_library["name"]
                    existing_names = {item["name"] for item in libraries.values()}
                    number = 2
                    while new_library["name"] in existing_names:
                        new_library["name"] = f"{base_name} ({number})"
                        number += 1
                    st.session_state["libraries"][new_library["id"]] = new_library
                    st.session_state["pending_library_id"] = new_library["id"]
                    st.rerun()
        if library.get("import_report"):
            st.caption(f"Imported {library['abstract_count']} usable abstracts.")
            _render_import_report(library["import_report"])
        st.caption("Personal libraries and notes stay in this browser session only. Refreshing, closing or restarting may clear them. The demo library is unchanged.")
        st.markdown("[NCBI disclaimer and copyright](https://www.ncbi.nlm.nih.gov/About/disclaimer.html)")


def _render_import_report(report: dict) -> None:
    if report.get("unmatched_dois"):
        st.warning("No exact DOI match in PubMed: " + ", ".join(report["unmatched_dois"]))
    if report.get("no_abstract"):
        st.warning("Skipped — no abstract: " + ", ".join(report["no_abstract"]))
    if report.get("not_found"):
        st.warning("Not returned as PubMed article records: " + ", ".join(report["not_found"]))


def _pipeline_for_library(mode: str, k: int):
    library = _active_library()
    if library["source"] == "default":
        return get_pipeline(mode, k, DEFAULT_CHUNKING_STRATEGY,
                            DEFAULT_CHUNK_LIMIT, DEFAULT_CHUNK_OVERLAP)
    model_name = os.environ.get("LITERATURE_MODEL_PATH") or DEFAULT_MODEL
    identity = (library["id"], library["version"], mode, k, model_name,
                DEFAULT_CHUNKING_STRATEGY, DEFAULT_CHUNK_LIMIT, DEFAULT_CHUNK_OVERLAP)
    pipelines = st.session_state.setdefault("personal_pipelines", {})
    pipeline = pipelines.pop(identity, None)
    if pipeline is None:
        pipeline = create_pipeline(
            retrieval_mode=mode, k=k, articles=library["articles"],
            embedding_model=get_embedding_model(model_name) if mode != "bm25" else None,
        )
    pipelines[identity] = pipeline
    while len(pipelines) > MAX_PERSONAL_LIBRARIES:
        del pipelines[next(iter(pipelines))]
    return pipeline


@st.cache_resource(show_spinner=False)
def get_embedding_model(model_name: str):
    """Only model weights are shared; personal articles and indexes stay in the session."""
    return load_embedding_model(model_name, local_files_only=True)


@st.cache_resource(show_spinner=False)
def get_pipeline(retrieval_mode: str, k: int,
                 chunking_strategy: str = DEFAULT_CHUNKING_STRATEGY,
                 chunk_limit: int = DEFAULT_CHUNK_LIMIT,
                 chunk_overlap: int = DEFAULT_CHUNK_OVERLAP):
    """Cache only the public demo pipeline. Personal pipelines remain in session_state."""
    return create_pipeline(retrieval_mode=retrieval_mode, k=k,
                           chunking_strategy=chunking_strategy,
                           chunk_limit=chunk_limit, chunk_overlap=chunk_overlap,
                           embedding_model=(get_embedding_model(
                               os.environ.get("LITERATURE_MODEL_PATH") or DEFAULT_MODEL)
                               if retrieval_mode != "bm25" else None))


def _linkify_pmids(text: str) -> str:
    """把回答里的 PMID 变成 PubMed 链接（只改展示，不改文本）。"""
    return _PMID_RE.sub(
        lambda m: f"[{m.group(0)}](https://pubmed.ncbi.nlm.nih.gov/{m.group(1)}/)",
        text,
    )


def _render_status(result: dict, lang: str) -> None:
    status = result.get("answer_status")
    renderer = {
        "answered": st.info,
        "partially_answered": st.warning,
        "insufficient_evidence": st.info,
    }.get(status)
    if renderer is None:
        st.error(t(lang, "status_failed"))
    else:
        renderer(t(lang, {
            "answered": "status_answered",
            "partially_answered": "status_partial",
            "insufficient_evidence": "status_insufficient",
        }[status]))


def _render_metrics(result: dict, lang: str) -> None:
    check = result.get("citation_check") or {}
    ev_val = result.get("evidence_validation") or {}
    acc = check.get("citation_accuracy")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(t(lang, "metric_citation"), "—" if acc is None else f"{acc:.0%}", border=True)
    c2.metric(t(lang, "metric_verbatim"),
              (f"{ev_val['n_verbatim_ok']}/{ev_val['n_kept']}"
               if ev_val.get("n_kept") else "—"), border=True)
    c3.metric(t(lang, "metric_retrieved"),
              len(result.get("retrieved_pmids") or []), border=True)
    c4.metric(t(lang, "metric_latency"),
              f"{result.get('latency_s', 0):.1f}s", border=True)


def _render_evidence(result: dict, lang: str) -> None:
    evidence = result.get("evidence") or []
    if not evidence:
        st.info(t(lang, "no_evidence"))
        return

    def row_label(index, ev):
        return t(lang, evidence_check(result, index))

    rows = []
    for index, ev in enumerate(evidence):
        dose = " ".join(
            str(x) for x in (ev.get("dose"), ev.get("dose_unit")) if x
        ) or "—"
        rows.append({
            t(lang, "col_pmid"): ev.get("pmid", ""),
            t(lang, "col_year"): ev.get("year") or "—",
            t(lang, "col_study_type"): ev.get("study_type", ""),
            t(lang, "col_species"): ev.get("species_or_population", ""),
            t(lang, "col_dose"): dose,
            t(lang, "col_route"): ev.get("route") or "—",
            t(lang, "col_duration"): ev.get("duration") or "—",
            t(lang, "col_endpoint"): ev.get("endpoint", ""),
            t(lang, "col_direction"): ev.get("result_direction", ""),
            t(lang, "col_verbatim"): row_label(index, ev),
        })
    st.caption(t(lang, "evidence_intro"))
    articles = {str(a.get("pmid")): a for a in result.get("retrieved_articles") or []}
    truncated_sources = source_warnings(result)
    for index, ev in enumerate(evidence):
        title = ev.get("title") or f"PMID {ev.get('pmid')}"
        with st.container(border=True):
            st.markdown(f"**{ev.get('evidence_id') or index + 1}. {title}**")
            meta = " · ".join(
                str(x) for x in (
                    ev.get("year"), ev.get("study_type"),
                    ev.get("species_or_population"),
                    ev.get("route"),
                    ev.get("duration"),
                ) if x
            )
            if meta:
                st.caption(meta)
            st.caption(t(lang, "linked_answer"))
            for quote in ev.get("answer_quotes") or []:
                st.code(quote, language="text", wrap_lines=True)
            binding = binding_check(result, index)
            (st.caption if binding == "binding_ok" else st.warning)(t(lang, binding))
            for row in (result.get("claim_bindings") or {}).get("rows", []):
                if row.get("evidence_index") == index and row.get("pmid") == ev.get("pmid"):
                    for issue in row.get("issues") or []:
                        st.warning(t(lang, "binding_issue_" + issue))
            role = ev.get("evidence_role")
            st.caption(t(lang, "evidence_role", role=t(lang, "role_" + role)
                         if role in {"supports", "contradicts", "background"} else "—"))
            if ev.get("result"):
                st.caption(t(lang, "legacy_result"))
                st.write(ev["result"])
            st.caption(t(lang, "evidence_sentence"))
            st.code(ev.get("evidence_sentence") or "—", language="text", wrap_lines=True)
            check_key = evidence_check(result, index)
            if check_key == "verbatim_ok":
                st.caption(row_label(index, ev))
            else:
                st.warning(row_label(index, ev))
            pmid = str(ev.get("pmid") or "")
            if pmid in truncated_sources:
                st.warning(t(lang, "source_truncated", marker=truncated_sources[pmid]))
            if re.fullmatch(r"[1-9]\d{0,8}", pmid):
                st.link_button(f"PubMed · {pmid}", f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/")
            if ev.get("limitations"):
                st.markdown(
                    f"**{t(lang, 'evidence_limitations')}**：{ev['limitations']}"
                )
            else:
                st.caption(t(lang, "limitations_unknown"))
            with st.expander(t(lang, "source_context")):
                st.write(articles.get(pmid, {}).get("abstract") or t(lang, "source_unavailable"))
            st.checkbox(t(lang, "select_evidence", n=index + 1),
                        key=f"reading_select_{index}")
    with st.expander(t(lang, "evidence_table")):
        st.dataframe(pd.DataFrame(rows), hide_index=True)


def _prepare_reading_draft(result: dict) -> None:
    """Keep separate session drafts, including the answer each note belongs to."""
    fingerprint = hashlib.sha256(json.dumps(result, sort_keys=True, ensure_ascii=False,
                                            default=str).encode("utf-8")).hexdigest()
    if st.session_state.get("reading_result_id") != fingerprint:
        _capture_reading_draft()
        for key in list(st.session_state):
            if key.startswith("reading_select_") or key in {"reading_title", "reading_notes"}:
                del st.session_state[key]
        st.session_state["reading_result_id"] = fingerprint
        draft = st.session_state.setdefault("reading_drafts", {}).get(fingerprint, {})
        st.session_state["reading_title"] = draft.get("title", (result.get("question") or "")[:160])
        st.session_state["reading_notes"] = draft.get("notes", "")
        for index in draft.get("selected", []):
            st.session_state[f"reading_select_{index}"] = True
        st.session_state["reading_active_result"] = result
    _capture_reading_draft()


def _capture_reading_draft() -> None:
    result = st.session_state.get("reading_active_result")
    fingerprint = st.session_state.get("reading_result_id")
    if result is None or not fingerprint:
        return
    st.session_state.setdefault("reading_drafts", {})[fingerprint] = {
        "result": result,
        "title": st.session_state.get("reading_title", (result.get("question") or "")[:160]),
        "notes": st.session_state.get("reading_notes", ""),
        "selected": [i for i in range(len(result.get("evidence") or []))
                     if st.session_state.get(f"reading_select_{i}", False)],
    }
    library_id = (result.get("library") or {}).get("id", DEFAULT_LIBRARY_ID)
    st.session_state.setdefault("library_last_result", {})[library_id] = result


def _current_reading_card(result: dict) -> dict:
    selected = [i for i in range(len(result.get("evidence") or []))
                if st.session_state.get(f"reading_select_{i}", False)]
    return make_reading_card(result, selected, st.session_state.get("reading_title", ""),
                             st.session_state.get("reading_notes", ""))


def _restore_reading_draft() -> None:
    draft_id = st.session_state.get("draft_select")
    if not draft_id:
        return
    _capture_reading_draft()
    draft = st.session_state["reading_drafts"][draft_id]
    library_id = (draft["result"].get("library") or {}).get("id", DEFAULT_LIBRARY_ID)
    if library_id != st.session_state.get("library_id", DEFAULT_LIBRARY_ID):
        raise ValueError("Switch to the original library before opening this draft.")
    st.session_state["result"] = draft["result"]
    st.session_state["question_text"] = draft["result"].get("question", "")
    st.session_state.pop("request_error", None)
    st.session_state.pop("request_failure", None)
    st.session_state["draft_select"] = None


def _render_draft_history(lang: str) -> None:
    drafts = st.session_state.get("reading_drafts", {})
    current = st.session_state.get("reading_result_id") if "result" in st.session_state else None
    library_id = st.session_state.get("library_id", DEFAULT_LIBRARY_ID)
    previous = [key for key in reversed(drafts) if key != current and
                (drafts[key]["result"].get("library") or {}).get("id", DEFAULT_LIBRARY_ID) == library_id]
    if previous:
        with st.expander(t(lang, "draft_history", n=len(previous))):
            st.selectbox(t(lang, "draft_choose"), options=previous, index=None,
                         format_func=lambda key: drafts[key]["result"].get("question") or drafts[key]["title"],
                         key="draft_select", on_change=_restore_reading_draft)
            st.caption(t(lang, "draft_storage"))


def _render_reading_editor(result: dict, lang: str) -> None:
    st.caption(t(lang, "reading_storage"))
    selected = [i for i in range(len(result.get("evidence") or []))
                if st.session_state.get(f"reading_select_{i}", False)]
    st.caption(t(lang, "reading_selected", n=len(selected)))
    if not selected and result.get("evidence"):
        st.caption(t(lang, "reading_select_hint"))
    st.text_input(t(lang, "reading_title"), key="reading_title", max_chars=160)
    st.text_area(t(lang, "reading_notes"), key="reading_notes", height=140)
    if validation_status(result) in {"failed", "warning", "not_checked"}:
        st.warning(t(lang, "reading_unverified"))
    _capture_reading_draft()
    # A normal button submits pending editor values before preparing the download.
    # Native download_button starts its file request concurrently with that update.
    word_col, markdown_col = st.columns(2)
    word_clicked = word_col.button("Download Word (.docx)", key="reading_download_word", type="primary")
    markdown_clicked = markdown_col.button("Download Markdown", key="reading_download")
    if word_clicked:
        st.html(reading_card_download_html(_current_reading_card(result), "docx"),
                unsafe_allow_javascript=True)
    if markdown_clicked:
        st.html(reading_card_download_html(_current_reading_card(result)),
                unsafe_allow_javascript=True)


def _render_validation(result: dict, lang: str) -> None:
    if (result.get("binding_repair") or {}).get("accepted"):
        st.caption(t(lang, "binding_repaired"))
    status = validation_status(result)
    renderer = {"failed": st.error, "warning": st.warning, "passed": st.success,
                "not_checked": st.warning, "not_applicable": st.info}[status]
    renderer(t(lang, f"validation_{status}"))
    consistency = result.get("citation_consistency") or {}
    if consistency.get("body_without_evidence"):
        st.error(t(lang, "body_without_evidence",
                   pmids=", ".join(consistency["body_without_evidence"])))
    if consistency.get("missing_body_citations"):
        st.error(t(lang, "missing_body_citations"))
    if consistency.get("missing_evidence"):
        st.error(t(lang, "missing_supporting_evidence"))
    if consistency.get("evidence_not_cited"):
        st.warning(t(lang, "evidence_not_cited",
                     pmids=", ".join(consistency["evidence_not_cited"])))
    bindings = result.get("claim_bindings") or {}
    if bindings.get("status") == "failed":
        st.error(t(lang, "binding_failed"))
    if bindings.get("unbound_citations"):
        st.error(t(lang, "unbound_citations", pmids=", ".join(dict.fromkeys(
            row["pmid"] for row in bindings["unbound_citations"]))))
    st.caption(t(lang, "validation_scope"))


def _render_checks(result: dict, lang: str) -> None:
    st.subheader(t(lang, "section_checks"))
    check = result.get("citation_check") or {}
    n_cited = check.get("n_cited", 0)
    if not n_cited:
        st.caption(t(lang, "citation_none"))
    else:
        st.write(t(lang, "citation_summary", n=n_cited,
                     ok=len(check.get("valid") or [])))
    if check.get("fabricated"):
        st.error(t(lang, "citation_fabricated", pmids=", ".join(check["fabricated"])))
    if check.get("in_corpus_not_retrieved"):
        st.warning(t(lang, "citation_not_retrieved",
                      pmids=", ".join(check["in_corpus_not_retrieved"])))

    evidence_check = result.get("evidence_validation")
    flags = (evidence_check or {}).get("flags") or []
    if flags:
        detail = "; ".join(
            f"PMID {f.get('pmid')}: {t(lang, 'issue_' + f.get('issue', 'unknown'))}"
            for f in flags
        )
        st.warning(t(lang, "evidence_flags", flags=detail))
    elif evidence_check is None or not evidence_check:
        st.caption(t(lang, "evidence_not_checked"))
    elif not evidence_check.get("n_raw"):
        st.caption(t(lang, "evidence_no_entries"))
    else:
        st.caption(t(lang, "evidence_flags_none"))

    if result.get("parse_error"):
        st.error(t(lang, "parse_error", err=result["parse_error"]))


def _render_limitations(result: dict, lang: str) -> None:
    if result.get("limitations"):
        st.markdown(f"**{t(lang, 'limitations_text')}**")
        st.write(result["limitations"])
    if result.get("disclaimer"):
        st.caption(f"**{t(lang, 'disclaimer_text')}**：{result['disclaimer']}")
    st.caption(t(lang, "research_only"))


def render_result(result: dict, lang: str) -> None:
    if result.get("processing_status") in {"api_error", "retrieval_error", "internal_error"}:
        _render_request_failure(result, lang)
        return
    _prepare_reading_draft(result)
    if result.get("question"):
        st.subheader(t(lang, "current_question"))
        st.write(result["question"])
    if result.get("library"):
        library = result["library"]
        st.caption(f"Sources: {library['name']} · {library['abstract_count']} abstracts")
    # Routine success needs only one check banner; partial/failed answers stay explicit.
    if result.get("answer_status") != "answered":
        _render_status(result, lang)
    _render_validation(result, lang)
    st.subheader(t(lang, "section_answer"))
    st.markdown(_linkify_pmids(result.get("answer") or ""))
    with st.expander(t(lang, "section_evidence"), expanded=False):
        _render_evidence(result, lang)
    with st.expander(t(lang, "reading_editor"), expanded=False):
        _render_reading_editor(result, lang)
    with st.expander(t(lang, "technical_details")):
        _render_metrics(result, lang)
        _render_checks(result, lang)
    with st.expander(t(lang, "section_limitations"), expanded=False):
        _render_limitations(result, lang)


def _render_request_failure(result: dict, lang: str) -> None:
    error_type = result.get("error_type") or result.get("processing_status")
    if error_type not in {"api_timeout", "api_rate_limit", "api_unavailable", "api_auth",
                          "api_configuration", "api_error", "retrieval_error", "internal_error"}:
        error_type = "internal_error"
    st.error(t(lang, error_type))
    articles = result.get("retrieved_articles") or []
    if articles:
        with st.expander(t(lang, "retrieved_before_failure")):
            st.caption(t(lang, "retrieved_without_answer"))
            for article in articles:
                st.write(article.get("title") or f"PMID {article.get('pmid', '')}")
                st.write(article.get("abstract") or t(lang, "source_unavailable"))


def _render_question_input(lang: str) -> bool:
    def _fill_example() -> None:
        idx = st.session_state.get("example_select")
        if idx is not None:
            st.session_state["question_text"] = EXAMPLES[idx]["en"]

    if st.session_state.get("library_id", DEFAULT_LIBRARY_ID) == DEFAULT_LIBRARY_ID:
        with st.expander(t(lang, "examples_help"), expanded=False):
            st.selectbox(
                t(lang, "examples_label"), options=list(range(len(EXAMPLES))), index=None,
                format_func=lambda i: EXAMPLES[i]['en'],
                placeholder=t(lang, "examples_placeholder"),
                on_change=_fill_example, key="example_select",
            )
    st.text_area(
        t(lang, "question_label"),
        key="question_text",
        height=100,
        placeholder="Ask a question about the papers in your current library…",
    )

    st.caption(t(lang, "question_privacy"))
    return st.button(t(lang, "ask_button"), type="primary", key="ask_question")


def main(*, show_competition_credit: bool = True) -> None:
    lang = "en"
    st.set_page_config(page_title=t(lang, "app_title"), page_icon="🧪",
                       layout="centered", initial_sidebar_state="auto")
    _ensure_libraries()
    if "pending_library_id" in st.session_state:
        _activate_library(st.session_state.pop("pending_library_id"))
        st.session_state["pmid_input"] = ""
        st.session_state["library_name"] = ""
    mode, k = DEFAULT_RETRIEVAL_MODE, DEFAULT_K
    if ("result" in st.session_state and st.session_state["result"].get("processing_status")
            not in {"api_error", "retrieval_error", "internal_error"}):
        if "library" not in st.session_state["result"]:
            st.session_state["result"] = {**st.session_state["result"],
                                          "library": library_manifest(_active_library())}
        _prepare_reading_draft(st.session_state["result"])
        st.session_state["reading_workspace"] = True

    if st.session_state.get("reading_workspace"):
        with st.sidebar:
            st.subheader(t(lang, "next_question"))
            _render_library_manager()
            submitted = _render_question_input(lang)
            _render_draft_history(lang)
        st.caption(t(lang, "app_title"))
    else:
        st.title(t(lang, "app_title"))
        st.caption(t(lang, "app_subtitle"))
        _render_library_manager()
        submitted = _render_question_input(lang)

    if submitted:
        question = (st.session_state.get("question_text") or "").strip()
        if not question:
            st.warning(t(lang, "empty_question"))
        else:
            _submit_question(question, mode, k, lang)

    if st.session_state.get("request_error"):
        st.error(t(lang, st.session_state["request_error"]))
    if st.session_state.get("request_failure"):
        _render_request_failure(st.session_state["request_failure"], lang)
    if "result" in st.session_state:
        render_result(st.session_state["result"], lang)

    if show_competition_credit:
        render_competition_credit()


def _submit_question(question: str, mode: str, k: int, lang: str) -> None:
    library_snapshot = library_manifest(_active_library())
    _capture_reading_draft()
    # A failed new request must not leave the previous answer on screen.
    for key in ("result", "result_config", "reading_result_id", "reading_active_result",
                "request_error", "request_failure"):
        st.session_state.pop(key, None)
    try:
        with st.spinner(t(lang, "spinner_prepare"), show_time=True):
            pipeline = _pipeline_for_library(mode, k)
    except Exception as exc:
        logger.error("Pipeline initialization failed (%s)", type(exc).__name__)
        st.session_state["request_error"] = "pipeline_error"
    else:
        try:
            with st.spinner(t(lang, "spinner"), show_time=True):
                result = answer_question(pipeline, question)
        except RetrievalError as exc:
            logger.error("Literature retrieval failed (%s)", type(exc).__name__)
            st.session_state["request_error"] = "retrieval_error"
        except Exception as exc:
            logger.error("Answer processing failed (%s)", type(exc).__name__)
            st.session_state["request_error"] = "internal_error"
        else:
            result = {**result, "library": library_snapshot}
            if result.get("processing_status") in {"api_error", "retrieval_error", "internal_error"}:
                st.session_state["request_failure"] = result
            else:
                st.session_state["result"] = result
    st.rerun()


if __name__ == "__main__":
    main()
