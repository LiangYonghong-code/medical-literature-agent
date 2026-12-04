"""Deterministic cross-checks; these do not establish scientific claim support."""

from src.evaluation.citation_check import extract_citations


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
    if result.get("parse_error") or result.get("processing_status") == "parse_failed":
        return "failed"
    citation = result.get("citation_check")
    evidence = result.get("evidence_validation")
    consistency = result.get("citation_consistency")
    if ((citation or {}).get("fabricated")
            or (citation or {}).get("in_corpus_not_retrieved")
            or (evidence or {}).get("flags")
            or (consistency or {}).get("status") == "failed"):
        return "failed"
    if not all(isinstance(report, dict) and report
               for report in (citation, evidence, consistency)):
        return "not_checked"
    if consistency["status"] == "warning":
        return "warning"
    if not evidence.get("n_raw") and not citation.get("n_cited"):
        return "not_applicable"
    return "passed"
