"""Reading-note snapshots and UTF-8 Markdown export; no model calls or disk writes."""

from __future__ import annotations

from copy import deepcopy
import base64
from datetime import datetime, timezone
import json
import re
from uuid import uuid4

from src.evaluation.answer_validation import validation_status
from src.evaluation.citation_check import extract_citations


def source_warnings(result: dict) -> dict[str, str]:
    """Report explicit source truncation markers; absence is not proof of completeness."""
    warnings = {}
    for article in result.get("retrieved_articles") or []:
        marker = re.search(r"\bABSTRACT\s+TRUNCATED\b[^)\n]*",
                           article.get("abstract") or "", re.IGNORECASE)
        if marker:
            warnings[str(article.get("pmid") or "")] = marker.group(0)
    return warnings


def evidence_check(result: dict, index: int) -> str:
    """Use the existing per-entry report, never infer a pass from a PMID alone."""
    evidence = result.get("evidence") or []
    for row in (result.get("evidence_validation") or {}).get("rows", []):
        if (row.get("evidence_index") == index and index < len(evidence)
                and row.get("pmid") == evidence[index].get("pmid")):
            if row.get("verbatim_ok") is True:
                return "verbatim_ok"
            if row.get("verbatim_ok") is False:
                return "verbatim_bad"
    return "verbatim_unknown"


def binding_check(result: dict, index: int) -> str:
    evidence = result.get("evidence") or []
    for row in (result.get("claim_bindings") or {}).get("rows", []):
        if (row.get("evidence_index") == index and index < len(evidence)
                and row.get("pmid") == evidence[index].get("pmid")):
            return "binding_bad" if row.get("issues") or not row.get("bindings") else "binding_ok"
    return "binding_unknown"


def make_reading_card(result: dict, selected: list[int], title: str, notes: str) -> dict:
    """Snapshot selected evidence while retaining the complete answer and its warnings."""
    evidence = result.get("evidence") or []
    indices = sorted(set(i for i in selected if 0 <= i < len(evidence)))
    repair = result.get("binding_repair") or {}
    repair_audit = {key: repair.get(key) for key in (
        "status", "accepted", "original_answer_quotes")} if repair else None
    return deepcopy({
        "version": 5,
        "schema_version": result.get("schema_version", 1),
        "id": uuid4().hex,
        "saved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "title": title.strip() or "Literature reading card",
        "notes": notes,
        "question": result.get("question") or "",
        "answer": result.get("answer") or "",
        "answer_status": result.get("answer_status"),
        "validation_status": validation_status(result),
        "limitations": result.get("limitations") or "",
        "disclaimer": result.get("disclaimer") or "",
        "retrieval_config": result.get("retrieval_config") or {},
        "library": result.get("library") or {},
        "source_warnings": source_warnings(result),
        "checks": {**{key: result.get(key) for key in (
            "citation_check", "evidence_validation", "citation_consistency", "claim_bindings", "parse_error")},
            "binding_repair": repair_audit},
        "evidence": [{"index": i, "check": evidence_check(result, i),
                      "binding_check": binding_check(result, i),
                      "entry": evidence[i]} for i in indices],
        "answer_pmids": extract_citations(result.get("answer") or ""),
        "sources": [{key: article.get(key) or "" for key in ("pmid", "title", "year", "journal", "doi")}
                    for article in result.get("retrieved_articles") or []
                    if str(article.get("pmid")) in
                    (set(extract_citations(result.get("answer") or "")) |
                     {str(evidence[i].get("pmid")) for i in indices})],
    })


def _literal(value: object) -> str:
    """Fence untrusted text without allowing embedded fences to escape."""
    text = str(value or "")
    fence = "`" * max(3, 1 + max((len(x) for x in re.findall(r"`+", text)), default=0))
    return f"{fence}text\n{text}\n{fence}"


def reading_card_download_html(card: dict, format: str = "md") -> str:
    """Trigger a local download after editor values have reached the server.

    Only base64 file bytes and a generated hex token enter this fixed script.
    Notes, source text and titles never become executable HTML or JavaScript.
    """
    if format == "docx":
        from src.ui.word_reading_card import reading_card_docx
        data = reading_card_docx(card)
        mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    elif format == "md":
        data = reading_card_markdown(card).encode("utf-8")
        mime = "text/markdown;charset=utf-8"
    else:
        raise ValueError("Unsupported reading card format")
    payload = base64.b64encode(data).decode("ascii")
    token = uuid4().hex
    return f'''<span id="export-{token}" hidden></span>
<script>
(() => {{
  const marker = document.getElementById("export-{token}");
  if (!marker || marker.dataset.downloaded) return;
  marker.dataset.downloaded = "true";
  const bytes = Uint8Array.from(atob("{payload}"), char => char.charCodeAt(0));
  const url = URL.createObjectURL(new Blob([bytes], {{type: "{mime}"}}));
  const link = document.createElement("a");
  link.href = url;
  link.download = "reading-card-{token[:8]}.{format}";
  document.body.appendChild(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}})();
</script>'''


def reading_card_markdown(card: dict) -> str:
    """Bilingual headings; English model text and source quotes are not translated."""
    library = card.get("library") or {}
    scope = (f"{library.get('name', 'PubMed library')} · {library.get('abstract_count', '?')} abstracts"
             if library else "Library not recorded (legacy result)")
    lines = [
        "# 文献阅读卡 / Literature reading card", "", _literal(card["title"]), "",
        f"保存时间 / Saved at (UTC): {card['saved_at']}", "",
        "AI 辅助整理；个人笔记由用户填写。仅用于文献学习，不替代专业判断。",
        "AI-assisted notes; personal notes are user-written. For literature learning only.", "",
        "资料范围 / Scope:", _literal(scope),
        "来源、引用对应与原句匹配检查不证明结论获得充分支持。",
        "Source, citation and verbatim checks do not establish scientific claim support.", "",
        "## 阅读问题 / Reading question", _literal(card["question"]), "",
        "## AI 回答（未经用户改写）/ Original AI answer", _literal(card["answer"]), "",
        f"模型状态 / Model status: {card['answer_status']}",
        f"程序校验 / Program checks: {card['validation_status']}", "",
        "## 所选证据 / Selected evidence",
        "以下为用户选择的子集，不代表回答的全部依据；选择或保存不等于人工验证。",
        "This is a selected subset, not all support for the answer. Selection or saving is not verification.", "",
    ]
    if not card["evidence"]:
        lines.extend(["未选择证据 / No evidence selected.", ""])
    for item in card["evidence"]:
        ev = item["entry"]
        lines.extend([
            f"### Evidence {ev.get('evidence_id') or item['index'] + 1}",
            _literal(ev.get("title") or "Untitled"),
            f"逐字检查 / Verbatim check: {item['check']}",
            "对应回答片段 / Linked answer passages:",
            *[_literal(quote) for quote in ev.get("answer_quotes", [])],
            f"片段绑定检查 / Answer binding check: {item.get('binding_check', 'binding_unknown')}",
            "证据角色（模型标记）/ Evidence role (model assigned):", _literal(ev.get("evidence_role")),
            "英文证据原句 / Original evidence:", _literal(ev.get("evidence_sentence")),
            "来源字段与局限 / Source fields and limitations:",
            _literal(json.dumps({k: ev.get(k) for k in (
                "pmid", "year", "study_type", "species_or_population", "intervention",
                "dose", "dose_unit", "route", "duration", "endpoint", "result_direction", "evidence_id", "source_span",
                "limitations")}, ensure_ascii=False, indent=2)), "",
        ])
        if not ev.get("answer_quotes"):
            lines.append("未记录回答绑定 / No answer binding recorded.")
        if ev.get("result"):
            lines.extend(["历史模型概括（非回答绑定）/ Legacy model summary (not an answer binding):",
                          _literal(ev["result"])])
        pmid = str(ev.get("pmid") or "")
        if re.fullmatch(r"[1-9]\d{0,8}", pmid):
            lines.extend([f"[PubMed · {pmid}](https://pubmed.ncbi.nlm.nih.gov/{pmid}/)", ""])
    lines.extend(["## 正文引用索引 / Answer citation index",
                  "链接仅按正文编号生成，来源有效性见下方校验记录。",
                  "Links reflect IDs in the answer; see validation records for source validity."])
    for pmid in card["answer_pmids"]:
        lines.append(f"- [PMID {pmid}](https://pubmed.ncbi.nlm.nih.gov/{pmid}/)")
    if card.get("sources"):
        lines.extend(["", "## 文献来源 / Source metadata",
                      _literal(json.dumps(card["sources"], ensure_ascii=False, indent=2))])
    if card.get("source_warnings"):
        lines.extend(["", "## 来源完整性提示 / Source completeness notices",
                      "以下来源明确标注摘要截断；逐字匹配通过不代表摘要完整。",
                      "These sources explicitly mark their abstracts as truncated; verbatim checks do not establish completeness."])
        for pmid, marker in card["source_warnings"].items():
            lines.append(_literal(f"PMID {pmid}: {marker}"))
    lines.extend(["", "## 整体局限 / Overall limitations", _literal(card["limitations"]),
                  _literal(card["disclaimer"]), "", "## 我的理解与疑问 / My notes and questions",
                  _literal(card["notes"]), "", "## 校验记录 / Validation records",
                  _literal(json.dumps(card["checks"], ensure_ascii=False, indent=2)), "",
                  "## 检索配置 / Retrieval configuration",
                  _literal(json.dumps(card["retrieval_config"], ensure_ascii=False, indent=2)), "",
                  "## 文献库记录 / Library snapshot",
                  _literal(json.dumps(library, ensure_ascii=False, indent=2)), ""])
    return "\n".join(lines)
