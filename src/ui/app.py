"""Streamlit 问答页：输入问题 → 混合检索 → 结构化回答 + 证据回查可视化。

启动（项目根目录，WSL 中）：
    ~/venv/bin/python -m streamlit run src/ui/app.py

或直接运行 scripts/run_ui.sh。
界面只做展示；检索与生成仍走 src/service.py → src/pipeline.py。
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pandas as pd
import streamlit as st

from src.service import (answer_question, create_pipeline, DEFAULT_CHUNKING_STRATEGY,
                         DEFAULT_CHUNK_LIMIT, DEFAULT_CHUNK_OVERLAP)
from src.evaluation.answer_validation import validation_status
from src.ui.i18n import t

LANGUAGES = {"zh": "中文", "en": "English"}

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

_PMID_RE = re.compile(r"PMID\s*[:：]?\s*(\d{4,9})", re.IGNORECASE)


@st.cache_resource(show_spinner=False)
def get_pipeline(retrieval_mode: str, k: int,
                 chunking_strategy: str = DEFAULT_CHUNKING_STRATEGY,
                 chunk_limit: int = DEFAULT_CHUNK_LIMIT,
                 chunk_overlap: int = DEFAULT_CHUNK_OVERLAP):
    """模型与索引只加载一次；换检索配置时才重建。"""
    return create_pipeline(retrieval_mode=retrieval_mode, k=k,
                           chunking_strategy=chunking_strategy,
                           chunk_limit=chunk_limit, chunk_overlap=chunk_overlap)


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

    meta = []
    if result.get("question_type"):
        meta.append(f"{t(lang, 'question_type_label')}: {result['question_type']}")
    if result.get("confidence"):
        meta.append(f"{t(lang, 'confidence_label')}: {result['confidence']}")
    if meta:
        st.caption(" · ".join(meta))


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
    st.subheader(t(lang, "section_evidence"))
    evidence = result.get("evidence") or []
    if not evidence:
        st.info(t(lang, "no_evidence"))
        return

    checks = {row["evidence_index"]: row for row in
              (result.get("evidence_validation") or {}).get("rows", [])}

    def row_label(index, ev):
        check = checks.get(index)
        if check is None or check.get("pmid") != ev.get("pmid"):
            return t(lang, "verbatim_unknown")
        return t(lang, "verbatim_ok" if check["verbatim_ok"] else "verbatim_bad")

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
    st.dataframe(pd.DataFrame(rows), hide_index=True)

    for index, ev in enumerate(evidence):
        title = ev.get("title") or f"PMID {ev.get('pmid')}"
        header = f"PMID {ev.get('pmid')} · {ev.get('study_type')} · {title[:90]}"
        with st.expander(header):
            st.markdown(f"**{title}**")
            meta = " · ".join(
                str(x) for x in (
                    ev.get("species_or_population"),
                    ev.get("route"),
                    ev.get("duration"),
                ) if x
            )
            if meta:
                st.caption(meta)
            st.markdown(f"**{t(lang, 'evidence_result')}**：{ev.get('result') or '—'}")
            st.caption(t(lang, "evidence_sentence"))
            st.code(ev.get("evidence_sentence") or "—", language="text", wrap_lines=True)
            st.caption(row_label(index, ev))
            if ev.get("limitations"):
                st.markdown(
                    f"**{t(lang, 'evidence_limitations')}**：{ev['limitations']}"
                )


def _render_retrieval(result: dict, lang: str) -> None:
    st.subheader(t(lang, "section_retrieval"))
    articles = result.get("retrieved_articles") or []
    if not articles:
        st.caption("—")
        return

    rows = []
    for a in articles:
        scores = " / ".join(
            "—" if a.get(key) is None else f"{a[key]:.3f}"
            for key in ("fused_score", "dense_score", "bm25_score")
        )
        rows.append({
            t(lang, "col_pmid"): a.get("pmid", ""),
            t(lang, "col_title"): a.get("title", ""),
            t(lang, "retrieval_score"): scores,
        })
    st.dataframe(pd.DataFrame(rows), hide_index=True)
    st.caption(t(lang, "retrieval_alias_hint" if result.get("retrieval_merge") == "best_rank"
                 else "retrieval_hint"))
    config = result.get("retrieval_config") or {}
    if config.get("chunking_strategy") == "sentence" and config.get("retrieval_mode") != "bm25":
        st.caption(t(lang, "retrieval_chunk_hint"))

    for a in articles:
        with st.expander(f"PMID {a.get('pmid')} · {(a.get('title') or '')[:90]}"):
            st.write(a.get("abstract") or "—")


def _render_validation(result: dict, lang: str) -> None:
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
    st.subheader(t(lang, "section_limitations"))
    if result.get("limitations"):
        st.markdown(f"**{t(lang, 'limitations_text')}**")
        st.write(result["limitations"])
    if result.get("disclaimer"):
        st.caption(f"**{t(lang, 'disclaimer_text')}**：{result['disclaimer']}")
    st.caption(t(lang, "research_only"))


def _render_query(result: dict, lang: str) -> None:
    if not result.get("retrieval_query"):
        return
    with st.expander(t(lang, "query_details")):
        st.caption(t(lang, "query_used"))
        for query in result.get("retrieval_queries") or [result["retrieval_query"]]:
            st.code(query, language="text", wrap_lines=True)


def render_result(result: dict, lang: str) -> None:
    _render_query(result, lang)
    _render_status(result, lang)
    _render_validation(result, lang)
    _render_metrics(result, lang)
    st.subheader(t(lang, "section_answer"))
    st.markdown(_linkify_pmids(result.get("answer") or ""))
    _render_evidence(result, lang)
    _render_retrieval(result, lang)
    _render_checks(result, lang)
    _render_limitations(result, lang)
    with st.expander(t(lang, "section_raw")):
        st.json(result, expanded=False)


def main() -> None:
    st.set_page_config(
        page_title="Medical Literature Evidence QA Agent",
        page_icon="🧪",
        layout="wide",
    )

    with st.sidebar:
        st.radio(
            t("zh", "sidebar_language"),
            options=list(LANGUAGES),
            format_func=lambda code: LANGUAGES[code],
            key="lang",
        )
        lang = st.session_state["lang"]

        st.divider()
        st.subheader(t(lang, "sidebar_settings"))
        k = st.selectbox(
            t(lang, "settings_k"), options=[3, 5, 8], index=1, key="top_k"
        )
        mode = st.selectbox(
            t(lang, "settings_mode"),
            options=["hybrid", "dense", "bm25"],
            format_func=lambda m: t(lang, f"mode_{m}"),
            key="retrieval_mode",
        )

        st.divider()
        st.caption(t(lang, "sidebar_corpus"))
        st.caption(t(lang, "sidebar_about"))

    lang = st.session_state["lang"]

    st.title(t(lang, "app_title"))
    st.caption(t(lang, "app_subtitle"))

    def _fill_example() -> None:
        idx = st.session_state.get("example_select")
        if idx is not None:
            st.session_state["question_text"] = EXAMPLES[idx]["en"]

    st.selectbox(
        t(lang, "examples_label"),
        options=list(range(len(EXAMPLES))),
        index=None,
        format_func=lambda i: f"{EXAMPLES[i]['qid']} · {EXAMPLES[i]['en']}",
        placeholder=t(lang, "examples_placeholder"),
        on_change=_fill_example,
        key="example_select",
    )
    st.text_area(
        t(lang, "question_label"),
        key="question_text",
        height=100,
        placeholder=t(lang, "question_placeholder"),
    )

    submitted = st.button(t(lang, "ask_button"), type="primary")

    if submitted:
        # A failed new request must not leave the previous answer on screen.
        st.session_state.pop("result", None)
        st.session_state.pop("result_config", None)
        question = (st.session_state.get("question_text") or "").strip()
        if not question:
            st.warning(t(lang, "empty_question"))
        else:
            try:
                pipeline = get_pipeline(mode, k, DEFAULT_CHUNKING_STRATEGY,
                                        DEFAULT_CHUNK_LIMIT, DEFAULT_CHUNK_OVERLAP)
            except Exception as exc:  # API key 缺失、模型/索引加载失败等
                st.error(t(lang, "pipeline_error", err=str(exc)))
                st.info(t(lang, "api_key_hint"))
            else:
                try:
                    with st.spinner(t(lang, "spinner"), show_time=True):
                        result = answer_question(pipeline, question)
                except Exception as exc:  # 网络/API 异常
                    st.error(t(lang, "answer_error", err=str(exc)))
                else:
                    st.session_state["result"] = result
                    st.session_state["result_config"] = {"mode": mode, "k": k}

    if "result" in st.session_state:
        st.divider()
        config = st.session_state.get("result_config")
        if config:
            mode_label = t(lang, f"mode_{config['mode']}")
            st.caption(
                f"{t(lang, 'settings_mode')}: {mode_label} · top-k {config['k']}"
            )
        render_result(st.session_state["result"], lang)


if __name__ == "__main__":
    main()
