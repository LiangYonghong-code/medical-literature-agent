"""Library snapshots: callers own the registry; no global private-library registry."""
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from uuid import uuid4

DEFAULT_LIBRARY_ID = "demo-paracetamol"
DEFAULT_PATH = Path(__file__).resolve().parents[1] / "data/raw/pubmed_articles.json"
MAX_PERSONAL_LIBRARIES = 5


def content_version(articles: list[dict]) -> str:
    return hashlib.sha256(json.dumps(articles, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def default_library() -> dict:
    articles = json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
    return {"id": DEFAULT_LIBRARY_ID, "name": "Paracetamol demo", "source": "default",
            "version": content_version(articles), "articles": articles,
            "document_count": len(articles),
            "abstract_count": sum(bool(a.get("abstract", "").strip()) for a in articles)}


def personal_library(name: str, report: dict) -> dict:
    if not report["articles"]:
        raise ValueError("No usable abstracts were found. Your current library has not changed.")
    articles = deepcopy(report["articles"])
    return {"id": uuid4().hex, "name": name.strip()[:80] or "My PubMed papers",
            "source": "pubmed", "version": content_version(articles), "articles": articles,
            "document_count": len(articles), "abstract_count": len(articles),
            "imported_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "import_report": deepcopy({k: v for k, v in report.items() if k != "articles"})}


def library_manifest(library: dict) -> dict:
    return {**{key: library[key] for key in
               ("id", "name", "source", "version", "document_count", "abstract_count")},
            "pmids": [a["pmid"] for a in library["articles"]],
            "doi_matches": deepcopy(library.get("import_report", {}).get("doi_matches", {}))}
