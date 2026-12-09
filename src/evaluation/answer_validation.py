"""Deterministic cross-checks; these do not establish scientific claim support."""

import re

from src.evaluation.citation_check import extract_citations, citation_occurrences


def check_claim_bindings(answer: str, evidence: list[dict]) -> dict:
    """Check literal anchors, citation ownership and coverage of citation occurrences.

    This does not establish semantic support or coverage of uncited claims.
    Source-text checks remain in validate_evidence.
    """
    occurrences = citation_occurrences(answer)
    covered = set()
    rows, flags = [], []
    for index, ev in enumerate(evidence):
        pmid = str(ev.get("pmid") or "")
        row = {"evidence_index": index, "evidence_id": ev.get("evidence_id"),
               "pmid": pmid, "bindings": [], "issues": []}
        if ev.get("evidence_role") not in {"supports", "contradicts", "background"}:
            row["issues"].append("invalid_evidence_role")
        quotes = ev.get("answer_quotes") or []
        if not quotes:
            row["issues"].append("missing_answer_quotes")
        for quote in quotes:
            if not isinstance(quote, str) or not quote.strip():
                row["issues"].append("empty_answer_quote")
                continue
            start = answer.find(quote)
            if start < 0:
                row["issues"].append("answer_quote_not_found")
                continue
            if answer.find(quote, start + 1) >= 0:
                row["issues"].append("ambiguous_answer_quote")
                continue
            end = start + len(quote)
            if pmid not in extract_citations(quote):
                row["issues"].append("answer_quote_pmid_mismatch")
                continue
            without_citations = re.sub(
                r"\bPMIDs?\s*[:：]?\s*\d+(?:\s*[,;，；]\s*\d+)*", "", quote,
                flags=re.IGNORECASE)
            if not any(ch.isalpha() for ch in without_citations):
                row["issues"].append("answer_quote_without_claim")
                continue
            row["bindings"].append({"text": quote, "start": start, "end": end})
            covered.update(i for i, citation in enumerate(occurrences)
                           if citation["pmid"] == pmid
                           and start <= citation["start"] and citation["end"] <= end)
        row["issues"] = list(dict.fromkeys(row["issues"]))
        flags.extend({"evidence_index": index, "pmid": pmid, "issue": issue}
                     for issue in row["issues"])
        rows.append(row)
    unbound = [citation for i, citation in enumerate(occurrences) if i not in covered]
    return {
        "status": ("failed" if flags or unbound else
                   "passed" if evidence or occurrences else "not_applicable"),
        "rows": rows, "flags": flags, "unbound_citations": unbound,
        "semantic_support": "not_checked",
    }


def check_answer_evidence(answer: str, evidence: list[dict], answer_status: str) -> dict:
    """Compare body citations against the evidence remaining after validation."""
    cited = extract_citations(answer)
    evidence_pmids = list(dict.fromkeys(
        str(ev.get("pmid", "")).strip() for ev in evidence if ev.get("pmid")
    ))
    missing = [pmid for pmid in cited if pmid not in evidence_pmids]
    extra = [pmid for pmid in evidence_pmids if pmid not in cited]
    expects_support = answer_status in {"answered", "partially_answered"}
    missing_citations = expects_support and not cited
    missing_evidence = expects_support and not evidence
    if missing or missing_citations or missing_evidence:
        status = "failed"
    elif extra:
        status = "warning"
    elif not cited and not evidence:
        status = "not_applicable"
    else:
        status = "passed"
    return {
        "status": status,
        "body_pmids": cited,
        "evidence_pmids": evidence_pmids,
        "body_without_evidence": missing,
        "evidence_not_cited": extra,
        "missing_body_citations": missing_citations,
        "missing_evidence": missing_evidence,
    }


def validation_status(result: dict) -> str:
    """Keep program validation independent from the model's answer_status.

    Missing reports (including older saved outputs) must never imply a pass.
    """
    if result.get("parse_error") or result.get("processing_status") in {
        "parse_failed", "api_error", "retrieval_error", "internal_error"
    }:
        return "failed"
    citation = result.get("citation_check")
    evidence = result.get("evidence_validation")
    consistency = result.get("citation_consistency")
    bindings = result.get("claim_bindings")
    if ((citation or {}).get("fabricated")
            or (citation or {}).get("in_corpus_not_retrieved")
            or (evidence or {}).get("flags")
            or (consistency or {}).get("status") == "failed"
            or (bindings or {}).get("status") == "failed"):
        return "failed"
    if not all(isinstance(report, dict) and report
               for report in (citation, evidence, consistency)):
        return "not_checked"
    if consistency["status"] == "warning":
        return "warning"
    if not evidence.get("n_raw") and not citation.get("n_cited"):
        return "not_applicable"
    if not bindings or bindings.get("status") != "passed":
        return "not_checked"
    return "passed"
