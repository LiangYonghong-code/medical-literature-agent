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


_LIVER_PATTERN = re.compile(
    r"\b(?:liver\s+(?:injury|damage|failure)|hepatic\s+(?:injury|necrosis)|"
    r"hepatotoxic(?:ity)?)\b", re.IGNORECASE)
_MECHANISM_PATTERN = re.compile(r"\b(?:mechanisms?|pathogenesis)\b", re.IGNORECASE)
_CAUSAL_QUESTION_PATTERN = re.compile(
    r"\b(?:how|why)\s+(?:does|do|did|can|could|would|might|is|are|was|were)\b",
    re.IGNORECASE)
_CAUSAL_PATTERN = re.compile(
    r"\b(?:caus(?:e[sd]?|ing)|induc(?:e[sd]?|ing)|lead(?:s|ing)?\s+to|"
    r"result(?:s|ing)?\s+in)\b", re.IGNORECASE)
_OVERDOSE_PATTERN = re.compile(r"\b(?:overdos(?:e|es|age)|poisoning)\b", re.IGNORECASE)

_EXPANSION = (
    "acetaminophen overdosage poisoning hepatotoxicity liver necrosis "
    "acute liver failure ALF toxic metabolite reactive metabolite "
    "metabolite exhaust"
)


def expand_query(question: str) -> str:
    """Expand explicit liver-injury mechanism questions without adding overdose context."""
    q = question or ""
    mechanism = _MECHANISM_PATTERN.search(q) or (
        _CAUSAL_QUESTION_PATTERN.search(q) and _CAUSAL_PATTERN.search(q))
    if _DRUG_PATTERN.search(q) and _LIVER_PATTERN.search(q) and mechanism:
        terms = _EXPANSION if _OVERDOSE_PATTERN.search(q) else "hepatotoxicity hepatic injury"
        return question + " " + terms
    return question
