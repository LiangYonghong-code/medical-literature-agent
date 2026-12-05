"""Bounded PubMed PMID imports. No user data, files or responses are cached globally."""
from __future__ import annotations

import re
import socket
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

MAX_PMIDS = 50
MAX_RESPONSE_BYTES = 8 * 1024 * 1024
EFETCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
MAX_DOI_CANDIDATES = 250
# Only request pacing is shared across sessions, never IDs or response bodies.
_rate_lock = threading.Lock()
_last_request = 0.0


class PubMedImportError(ValueError):
    """An actionable import error safe to display without server internals."""


def parse_pmids(text: str) -> list[str]:
    if len(text) > 5000:
        raise PubMedImportError("Please paste at most 50 PMIDs.")
    tokens = re.split(r"[\s,;，；]+", re.sub(r"\bPMID\s*[:：]?\s*", "", text.strip(), flags=re.I))
    if not tokens or not tokens[0]:
        raise PubMedImportError("Paste at least one PMID to import.")
    if any(not re.fullmatch(r"[1-9][0-9]{0,8}", token) for token in tokens if token):
        raise PubMedImportError("Use PMID numbers separated by spaces, commas or new lines; do not paste URLs or DOIs.")
    pmids = list(dict.fromkeys(token for token in tokens if token))
    if len(pmids) > MAX_PMIDS:
        raise PubMedImportError(f"Import up to {MAX_PMIDS} unique PMIDs at a time.")
    return pmids


def _text(node: ET.Element, path: str) -> str:
    element = node.find(path)
    return "" if element is None else "".join(element.itertext()).strip()


def parse_identifiers(text: str) -> tuple[list[str], list[str]]:
    """Accept PMIDs and DOIs, including doi.org links; never visit pasted URLs."""
    if len(text) > 5000:
        raise PubMedImportError("Paste at most 50 identifiers (up to 5,000 characters).")
    text = re.sub(r"\b(?:PMID|DOI)\s*[:：]\s*", "", text.strip(), flags=re.I)
    text = re.sub(r"\bPMID\s+", "", text, flags=re.I)
    # Delimiters inside older DOI suffixes (e.g. SICI) remain intact. Separate
    # DOI lists at new identifiers; numeric-only lists retain the old syntax.
    text = re.sub(r"[,;，；](?=\s*(?:10\.\d{4,9}/|https?://|[1-9]\d{0,8}(?:[,;，；\s]|$)))", " ", text)
    pmids, dois = [], []
    for token in text.split():
        if re.fullmatch(r"[1-9]\d{0,8}[,;，；]?", token):
            pmids.append(token.rstrip(",;，；"))
            continue
        token = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", token, flags=re.I)
        # Quotes and query operators are not allowed to escape the exact aid query.
        if re.fullmatch(r'10\.\d{4,9}/[^\s"<>\[\]*?\\]+', token):
            dois.append(token.lower())
            continue
        if token.upper().startswith("PMC"):
            raise PubMedImportError("That is a PMCID. Use the article's PMID or DOI instead.")
        raise PubMedImportError("Paste PMID numbers or DOIs (doi.org links also work), one per line.")
    pmids, dois = list(dict.fromkeys(pmids)), list(dict.fromkeys(dois))
    if not pmids and not dois:
        raise PubMedImportError("Paste at least one PMID or DOI to import.")
    if len(pmids) + len(dois) > MAX_PMIDS:
        raise PubMedImportError("Import up to 50 unique identifiers at a time.")
    return pmids, dois


def parse_pubmed_xml(xml: bytes, requested: list[str]) -> dict:
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as exc:
        raise PubMedImportError("PubMed returned an unreadable response. Please retry.") from exc
    if root.tag != "PubmedArticleSet":
        raise PubMedImportError("PubMed did not return article records. Please retry.")
    if root.find(".//ERROR") is not None:
        raise PubMedImportError("PubMed could not process these PMIDs. Please check them and retry.")
    records = {}
    for record in root.findall("PubmedArticle"):
        pmid = _text(record, "MedlineCitation/PMID")
        if pmid not in requested or pmid in records:
            continue
        article = record.find("MedlineCitation/Article")
        if article is None:
            continue
        parts = []
        for section in article.findall("Abstract/AbstractText"):
            body = "".join(section.itertext()).strip()
            if body:
                label = section.get("Label")
                parts.append(f"{label}: {body}" if label else body)
        year = _text(article, "Journal/JournalIssue/PubDate/Year")
        if not year:
            match = re.search(r"\b\d{4}\b", _text(article, "Journal/JournalIssue/PubDate/MedlineDate"))
            year = match.group() if match else ""
        records[pmid] = {
            "pmid": pmid, "title": _text(article, "ArticleTitle"),
            "abstract": "\n".join(parts), "year": year,
            "journal": _text(article, "Journal/Title"),
            "doi": (_text(record, "PubmedData/ArticleIdList/ArticleId[@IdType='doi']")
                    or _text(article, "ELocationID[@EIdType='doi']")),
        }
    return {
        "requested": list(requested),
        "articles": [records[p] for p in requested if p in records and records[p]["abstract"]],
        "no_abstract": [p for p in requested if p in records and not records[p]["abstract"]],
        "not_found": [p for p in requested if p not in records],
        "record_dois": {p: record["doi"] for p, record in records.items()},
    }


def _pace_request() -> None:
    global _last_request
    with _rate_lock:
        delay = max(0.0, 0.36 - (time.monotonic() - _last_request))
        if delay:
            time.sleep(delay)
        _last_request = time.monotonic()


def import_pmids(text: str) -> dict:
    pmids = parse_pmids(text)
    return _fetch_pmids(pmids)


def _fetch_pmids(pmids: list[str]) -> dict:
    return parse_pubmed_xml(_request_xml(EFETCH_URL, {"id": ",".join(pmids)}), pmids)


def _request_xml(endpoint: str, params: dict) -> bytes:
    body = urllib.parse.urlencode({"db": "pubmed", "retmode": "xml",
                                  "tool": "medical_literature_agent", **params}).encode("ascii")
    request = urllib.request.Request(endpoint, data=body, headers={
        "User-Agent": "medical-literature-agent/1.4",
        "Content-Type": "application/x-www-form-urlencoded",
    })
    for attempt in range(3):
        _pace_request()
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                xml = response.read(MAX_RESPONSE_BYTES + 1)
            if len(xml) > MAX_RESPONSE_BYTES:
                raise PubMedImportError("The response is too large. Import fewer PMIDs at a time.")
            return xml
        except urllib.error.HTTPError as exc:
            retryable = exc.code in {429, 500, 502, 503, 504}
            if not retryable or attempt == 2:
                raise PubMedImportError("PubMed is unavailable or rejected the request. Please retry shortly.") from exc
        except (urllib.error.URLError, TimeoutError, socket.timeout, OSError) as exc:
            if attempt == 2:
                raise PubMedImportError("Could not reach PubMed. Check the server connection and retry.") from exc
        time.sleep(attempt + 1)
    raise PubMedImportError("PubMed import failed. Please retry.")


def import_identifiers(text: str) -> dict:
    """Resolve exact DOI matches, deduplicate by PMID, then retain usable abstracts."""
    pmids, dois = parse_identifiers(text)
    if not dois:
        return import_pmids(" ".join(pmids))
    xml = _request_xml(ESEARCH_URL, {
        "term": " OR ".join(f'"{doi}"[aid]' for doi in dois),
        "retmax": str(MAX_DOI_CANDIDATES),
    })
    try:
        root = ET.fromstring(xml)
        if root.tag != "eSearchResult" or root.find(".//ERROR") is not None or root.find("ErrorList") is not None:
            raise ValueError()
        count = int(root.findtext("Count", "-1"))
        candidates = [node.text or "" for node in root.findall("IdList/Id")]
        if count < 0 or any(not re.fullmatch(r"[1-9]\d{0,8}", p) for p in candidates):
            raise ValueError()
        if count > MAX_DOI_CANDIDATES:
            raise PubMedImportError("Too many DOI matches. Import fewer identifiers at a time.")
        if len(candidates) != count:
            raise ValueError()
    except (ET.ParseError, ValueError) as exc:
        if isinstance(exc, PubMedImportError):
            raise
        raise PubMedImportError("PubMed returned an incomplete DOI lookup. Please retry.") from exc
    requested = list(dict.fromkeys(pmids + candidates))
    report = (_fetch_pmids(requested) if requested else
              {"requested": [], "articles": [], "no_abstract": [], "not_found": [], "record_dois": {}})
    matches = {doi: [p for p, value in report["record_dois"].items()
                     if value.strip().lower() == doi] for doi in dois}
    # PubMed search may tokenize punctuation; verify returned metadata before accepting.
    allowed = set(pmids) | {p for ids in matches.values() for p in ids}
    if len(allowed) > MAX_PMIDS:
        raise PubMedImportError("These identifiers match more than 50 articles. Import a smaller set.")
    report["requested"] = [p for p in requested if p in allowed]
    report["articles"] = [a for a in report["articles"] if a["pmid"] in allowed]
    for key in ("no_abstract", "not_found"):
        report[key] = [p for p in report[key] if p in allowed]
    report["record_dois"] = {p: d for p, d in report["record_dois"].items() if p in allowed}
    report.update(requested_dois=dois, doi_matches=matches,
                  unmatched_dois=[doi for doi, ids in matches.items() if not ids])
    return report
