"""Retrieval-only expansions: existing mechanism terms and optional drug aliases."""

from __future__ import annotations

import re

_DRUG_ALIASES = ("paracetamol", "acetaminophen")
_DRUG_PATTERN = re.compile(r"\b(?:paracetamol|acetaminophen)\b", re.IGNORECASE)


def expand_drug_aliases(query: str) -> str:
    """Append missing exact drug aliases once, preserving the input question.

    This is a retrieval-only vocabulary rule, not a translation or a source of
    medical conclusions. Existing names are matched case-insensitively as words.
    """
    present = {match.group().lower() for match in _DRUG_PATTERN.finditer(query)}
    if not present:
        return query
    missing = [name for name in _DRUG_ALIASES if name not in present]
    return query + " " + " ".join(missing) if missing else query


def drug_query_variants(query: str) -> list[str]:
    """Two equivalent retrieval queries in fixed order; no added medical concepts.

    If both names already occur, preserve the explicit wording (e.g. a question
    about naming differences) instead of collapsing its separate mentions.
    """
    present = {match.group().lower() for match in _DRUG_PATTERN.finditer(query)}
    if len(present) != 1:
        return [query]
    return [_DRUG_PATTERN.sub(name, query) for name in _DRUG_ALIASES]


def retrieval_queries(question: str, *, expand: bool = True, aliases: bool = False) -> list[str]:
    """Build the exact queries used by retrieval and exposed in result metadata."""
    if not expand:
        return [question]
    variants = drug_query_variants(question) if aliases else [question]
    return list(dict.fromkeys(expand_query(query) for query in variants))


_LIVER_TERMS = (
    "liver injury", "hepatic injury", "hepatotox",
    "hepatic necrosis", "liver damage", "liver failure",
)
_HOW_TERMS = ("mechanism", "how", "why", "pathogenesis", "cause")

_EXPANSION = (
    "acetaminophen overdosage poisoning hepatotoxicity liver necrosis "
    "acute liver failure ALF toxic metabolite reactive metabolite "
    "metabolite exhaust"
)


def expand_query(question: str) -> str:
    """只有当问题是「对乙酰氨基酚 + 肝损伤 + 机制(how/why/mechanism)」时才追加同义词。"""
    q = (question or "").lower()
    has_drug = "paracetamol" in q or "acetaminophen" in q
    has_liver = any(t in q for t in _LIVER_TERMS)
    has_how = any(t in q for t in _HOW_TERMS)
    if has_drug and has_liver and has_how:
        return question + " " + _EXPANSION
    return question
