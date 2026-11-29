"""为同时涉及对乙酰氨基酚、肝损伤和机制的英文问题扩展检索词。只修改检索 query，保留模型接收的原题。"""

from __future__ import annotations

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
