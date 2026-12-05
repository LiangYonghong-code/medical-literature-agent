"""结构化回答的解析、枚举归一化与证据回查。"""

from __future__ import annotations

import json
import re
from typing import Any, Optional

from pydantic import BaseModel, Field, field_validator

# 规范枚举值（与 check_gold_set.py 保持一致）

ALLOWED_STUDY_TYPES = {
    "RCT", "meta-analysis", "systematic_review", "narrative_review", "cohort",
    "case-control", "cross-sectional", "animal_in_vivo", "in_vitro",
    "case_report", "protocol", "other", "not_reported",
}
ALLOWED_DIRECTIONS = {"increase", "decrease", "no_difference", "mixed", "not_reported"}
ALLOWED_QUESTION_TYPES = {
    "efficacy", "pharmacokinetics", "safety", "clinical_use",
    "mechanism", "overdose_management", "pregnancy_child", "other",
}
ALLOWED_STATUS = {"answered", "partially_answered", "insufficient_evidence"}
ALLOWED_CONFIDENCE = {"high", "medium", "low"}

NOT_REPORTED = "not_reported"


def _norm(value: Any) -> str:
    """把任意值压成便于比对的小写无符号串。"""
    s = str(value or "").strip().lower()
    return re.sub(r"[^a-z0-9]+", "", s)


_STUDY_SYNONYMS = {
    "rct": "RCT", "randomizedcontrolledtrial": "RCT", "randomisedcontrolledtrial": "RCT",
    "metaanalysis": "meta-analysis", "systematicreview": "systematic_review",
    "narrativereview": "narrative_review", "review": "narrative_review",
    "cohort": "cohort", "cohortstudy": "cohort",
    "casecontrol": "case-control", "casecontrolstudy": "case-control",
    "crosssectional": "cross-sectional", "crosssectionalstudy": "cross-sectional",
    "animalinvivo": "animal_in_vivo", "animalstudy": "animal_in_vivo",
    "invivo": "animal_in_vivo", "animal": "animal_in_vivo",
    "invitro": "in_vitro", "cellstudy": "in_vitro",
    "casereport": "case_report", "caseseries": "case_report",
    "protocol": "protocol", "other": "other",
    "notreported": NOT_REPORTED, "na": NOT_REPORTED, "n": NOT_REPORTED,
    "unknown": NOT_REPORTED, "": NOT_REPORTED,
}

_DIRECTION_SYNONYMS = {
    "increase": "increase", "increased": "increase", "up": "increase",
    "decrease": "decrease", "decreased": "decrease", "down": "decrease",
    "nodifference": "no_difference", "nodiff": "no_difference",
    "nochange": "no_difference", "unchanged": "no_difference", "same": "no_difference",
    "mixed": "mixed", "notreported": NOT_REPORTED, "unknown": NOT_REPORTED,
    "na": NOT_REPORTED, "": NOT_REPORTED,
}

_STATUS_SYNONYMS = {
    "answered": "answered",
    "partiallyanswered": "partially_answered", "partial": "partially_answered",
    "insufficientevidence": "insufficient_evidence",
    "insufficient": "insufficient_evidence", "cannotanswer": "insufficient_evidence",
    "": "answered",
}

_CONFIDENCE_SYNONYMS = {
    "high": "high", "medium": "medium", "low": "low", "moderate": "medium", "": "low",
}


def normalize_enum(value: Any, table: dict[str, str], default: str) -> str:
    return table.get(_norm(value), default)


def normalize_study_type(value: Any) -> str:
    return normalize_enum(value, _STUDY_SYNONYMS, NOT_REPORTED)


def normalize_direction(value: Any) -> str:
    return normalize_enum(value, _DIRECTION_SYNONYMS, NOT_REPORTED)


def normalize_status(value: Any) -> str:
    status = _STATUS_SYNONYMS.get(_norm(value))
    if not _norm(value) or status is None:
        raise ValueError("Missing or invalid answer_status")
    return status


def normalize_confidence(value: Any) -> str:
    return normalize_enum(value, _CONFIDENCE_SYNONYMS, "low")


_QUESTION_SYNONYMS = {_norm(v): v for v in ALLOWED_QUESTION_TYPES}
_QUESTION_SYNONYMS.update({
    "overdose": "overdose_management",
    "pregnancy": "pregnancy_child",
    "clinical": "clinical_use",
    "pk": "pharmacokinetics",
})


def normalize_question_type(value: Any) -> str:
    return normalize_enum(value, _QUESTION_SYNONYMS, "other")


# pydantic 模型（结构约束，枚举放宽为 str）

class Evidence(BaseModel):
    pmid: str = ""
    title: str = ""
    year: Optional[str] = None
    study_type: str = NOT_REPORTED
    species_or_population: str = NOT_REPORTED
    intervention: Optional[str] = None
    dose: Optional[str] = None
    dose_unit: Optional[str] = None
    route: Optional[str] = None
    duration: Optional[str] = None
    endpoint: str = ""
    result_direction: str = NOT_REPORTED
    result: str = ""
    evidence_sentence: str = ""
    limitations: Optional[str] = None

    @field_validator("pmid", mode="before")
    @classmethod
    def normalize_pmid(cls, value):
        # PMID 常被模型写成数字；null 视为空串，交给 validate_evidence 丢弃。
        if value is None:
            return ""
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return str(value)
        return value

    @field_validator("year", "dose", "dose_unit", "route", "duration", mode="before")
    @classmethod
    def normalize_numeric_scalars(cls, value):
        # 仅转换数字；列表、字典和布尔值交给类型校验。
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return str(value)
        return value

    @field_validator("title", "study_type", "species_or_population",
                     "endpoint", "result_direction", "result", "evidence_sentence",
                     mode="before")
    @classmethod
    def normalize_null_strings(cls, value):
        return "" if value is None else value


class StructuredAnswer(BaseModel):
    question: str = ""
    question_type: str = "other"
    answer: str = Field(min_length=1)
    answer_status: str
    compound: str = ""
    target: Optional[str] = None
    evidence: list[Evidence] = Field(default_factory=list)
    contradictory_evidence: list = Field(default_factory=list)
    confidence: str = "low"
    limitations: str = ""
    disclaimer: str = "For literature research only; not a substitute for professional medical, pharmaceutical or toxicological judgement."

    @field_validator("answer_status")
    @classmethod
    def validate_status(cls, value):
        return normalize_status(value)

    @field_validator("evidence", "contradictory_evidence", mode="before")
    @classmethod
    def normalize_null_lists(cls, value):
        return [] if value is None else value

    @field_validator("question", "answer", "compound", "limitations", "disclaimer",
                     mode="before")
    @classmethod
    def normalize_null_strings(cls, value):
        return "" if value is None else value

    @field_validator("question_type", mode="before")
    @classmethod
    def normalize_null_question_type(cls, value):
        return "other" if value is None else value

    @field_validator("confidence", mode="before")
    @classmethod
    def normalize_null_confidence(cls, value):
        return "low" if value is None else value


# 解析 LLM 输出

_FENCE_RE = re.compile(r"```(?:json)?\s*(.*?)```", re.DOTALL | re.IGNORECASE)


def extract_json_text(raw: str) -> str:
    """剥掉 ```json ... ``` 代码围栏，取从第一个 { 到最后一个 } 的子串。"""
    m = _FENCE_RE.search(raw)
    text = m.group(1) if m else raw
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        return text
    return text[start:end + 1]


def parse_structured(raw: str) -> StructuredAnswer:
    """把 LLM 返回的文本解析成 StructuredAnswer；解析失败抛 ValueError。"""
    data = json.loads(extract_json_text(raw))
    return StructuredAnswer.model_validate(data)


def coerce_answer(sa: StructuredAnswer) -> dict:
    """把解析结果归一化成评测要用的 dict（枚举软归一化 + 字段落位）。"""
    evidence = []
    for ev in sa.evidence:
        evidence.append({
            "pmid": str(ev.pmid or "").strip(),
            "title": ev.title or "",
            "year": ev.year,
            # 三个评测字段 + 其它 schema 字段都保留
            "study_type": normalize_study_type(ev.study_type),
            "species_or_population": ev.species_or_population or NOT_REPORTED,
            "result_direction": normalize_direction(ev.result_direction),
            "intervention": ev.intervention,
            "dose": ev.dose,
            "dose_unit": ev.dose_unit,
            "route": ev.route,
            "duration": ev.duration,
            "endpoint": ev.endpoint or "",
            "result": ev.result or "",
            "evidence_sentence": ev.evidence_sentence or "",
            "limitations": ev.limitations,
        })
    return {
        "question": sa.question,
        "question_type": normalize_question_type(sa.question_type),
        "answer": sa.answer,
        "answer_status": normalize_status(sa.answer_status),
        "compound": sa.compound or "",
        "target": sa.target,
        "evidence": evidence,
        "contradictory_evidence": sa.contradictory_evidence,
        "confidence": normalize_confidence(sa.confidence),
        "limitations": sa.limitations or "",
        "disclaimer": sa.disclaimer or "",
    }


# 证据句逐字回查 + PMID 合法性

def _collapse_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s or "").strip()


def validate_evidence(
    evidence: list[dict],
    retrieved_pmids: list[str],
    abstract_map: dict[str, str],
) -> tuple[list[dict], dict]:
    """校验每条 evidence 的 PMID 是否来自检索、evidence_sentence 是否逐字原文。

    返回 (清洗后的 evidence, 校验报告)。
    - PMID 不在检索结果里：整条丢弃（会污染引用/字段指标）；
    - evidence_sentence 不是摘要逐字子串：保留但标记 not_verbatim，供失败分析。
    """
    retrieved = {str(p) for p in retrieved_pmids}
    clean: list[dict] = []
    flags: list[dict] = []
    rows: list[dict] = []
    for source_index, ev in enumerate(evidence):
        pmid = str(ev.get("pmid", "")).strip()
        if pmid not in retrieved:
            flags.append({"pmid": pmid, "issue": "pmid_not_retrieved",
                          "source_index": source_index})
            continue
        sentence = ev.get("evidence_sentence", "") or ""
        abstract = abstract_map.get(pmid, "")
        ok = bool(sentence) and _collapse_ws(sentence) in _collapse_ws(abstract)
        if not ok:
            flags.append({"pmid": pmid, "issue": "not_verbatim",
                          "source_index": source_index, "evidence_index": len(clean)})
        rows.append({"evidence_index": len(clean), "pmid": pmid, "verbatim_ok": ok})
        clean.append(ev)

    report = {
        "n_raw": len(evidence),
        "n_kept": len(clean),
        "n_verbatim_ok": len(clean) - sum(
            1 for f in flags if f["issue"] == "not_verbatim"),
        "flags": flags,
        "rows": rows,
    }
    return clean, report
