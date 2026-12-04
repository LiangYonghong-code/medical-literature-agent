"""Read verified English dev questions and hash experiment inputs."""

from __future__ import annotations

import csv
import hashlib
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# Set before importing model libraries; avoid background hub lookups as well.
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["TRANSFORMERS_OFFLINE"] = "1"

from src.evaluation.metrics import split_list


def read_dev() -> list[dict]:
    with (ROOT / "data/gold_set/split_v1.csv").open(encoding="utf-8-sig", newline="") as f:
        dev_ids = [r["qid"].strip() for r in csv.DictReader(f) if r["split"].strip() == "dev"]
    if not dev_ids or len(set(dev_ids)) != len(dev_ids):
        raise ValueError("Empty or duplicate dev split")
    with (ROOT / "data/gold_set/questions_v0.csv").open(encoding="utf-8-sig", newline="") as f:
        # Only retain dev records; no test questions are evaluated or exported.
        selected = [r for r in csv.DictReader(f) if r["qid"].strip() in set(dev_ids)]
    if len(selected) != len(dev_ids) or {r["qid"] for r in selected} != set(dev_ids):
        raise ValueError("Dev split and question records do not match")
    for row in selected:
        if row["status"] != "verified":
            raise ValueError(f"Unverified dev question: {row['qid']}")
        if not row["question_en"].strip():
            raise ValueError(f"Missing English question: {row['qid']}")
        if row["should_abstain"] != "1" and not split_list(row["gold_pmids"]):
            raise ValueError(f"Answerable question lacks gold: {row['qid']}")
    return sorted(selected, key=lambda row: row["qid"])


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

