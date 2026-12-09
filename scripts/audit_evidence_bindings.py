"""Recheck saved v2 outputs and render an answer/evidence packet; no API calls.

python scripts/audit_evidence_bindings.py --outputs path/to/outputs.jsonl
Artifacts are written beside the supplied outputs. This is not a semantic judge.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.evaluation.answer_validation import check_claim_bindings, validation_status
from src.evaluation.citation_check import citation_occurrences
from src.schema import validate_evidence


def literal(value: str) -> str:
    fence = "`" * max(3, 1 + max((len(s) for s in re.findall(r"`+", value)), default=0))
    return f"{fence}text\n{value}\n{fence}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--outputs", type=Path, required=True)
    args = parser.parse_args()
    raw = args.outputs.read_bytes()
    outputs = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
    audit = {"scope": "mechanical_only", "semantic_support": "not_checked",
             "outputs": args.outputs.as_posix(), "outputs_sha256": hashlib.sha256(raw).hexdigest(),
             "samples": []}
    lines = ["# 回答—证据绑定材料包（schema v2）", "",
             "本包由保存的新生成输出排版；不是人工金标或答案准确率报告。",
             "直接对应回答片段、原文摘录和来源；全文支持、摘录充分性及模型标记的角色仍需复核。",
             f"原始输出：`{args.outputs.name}`。待复核事项见同目录 `review.md`。", ""]
    for output in outputs:
        answer, evidence = output["answer"], output.get("evidence") or []
        articles = output.get("retrieved_articles") or []
        abstracts = {str(article["pmid"]): article["abstract"] for article in articles}
        checked, source_report = validate_evidence(evidence, output["retrieved_pmids"], abstracts)
        bindings = check_claim_bindings(answer, evidence)
        sample = {
            "qid": output.get("qid"), "schema_version": output.get("schema_version"),
            "answer_status": output.get("answer_status"), "validation_status": validation_status(output),
            "evidence_count": len(evidence), "verbatim_count": source_report["n_verbatim_ok"],
            "citation_occurrences": len(citation_occurrences(answer)),
            "unbound_citations": bindings["unbound_citations"],
            "binding_status": bindings["status"],
            "binding_report_reproducible": bindings == output.get("claim_bindings"),
            "source_locations_reproducible": len(checked) == len(evidence) and all(
                a.get("source_span") == b.get("source_span") for a, b in zip(checked, evidence)),
            "legacy_result_fields": sum("result" in ev for ev in evidence),
            "source_flags": source_report["flags"],
            "input_snapshot_available": bool(output.get("generation_prompt")) and bool(articles)
                and all(article["abstract"] in output["generation_prompt"] for article in articles),
        }
        audit["samples"].append(sample)
        lines.extend([f"## {output.get('qid')}", "", "**问题**", literal(output["question"]),
                      "", "**回答原文**", literal(answer), "",
                      f"模型状态：`{output.get('answer_status')}`；程序检查：`{sample['validation_status']}`。", ""])
        for ev in evidence:
            lines.extend([f"### {ev['evidence_id']} / PMID {ev['pmid']}", "",
                          f"证据角色（模型标记）：`{ev['evidence_role']}`。", "", "**对应回答片段（逐字）**", ""])
            lines.extend(literal(quote) for quote in ev["answer_quotes"])
            lines.extend(["", "**对应原文摘录**", literal(ev["evidence_sentence"]), "",
                          f"摘要位置（0 起始、右端不含）：`{json.dumps(ev.get('source_span'))}`。", ""])
        lines.extend(["**程序复查记录（不含语义判断）**", "```json",
                      json.dumps(sample, ensure_ascii=False, indent=2), "```", "",
                      "<details>", "<summary>当次实际输入的全部摘要</summary>", ""])
        for article in articles:
            lines.extend([f"PMID {article['pmid']}", literal(article["title"]),
                          literal(article["abstract"]), ""])
        lines.extend(["</details>", ""])
    folder = args.outputs.parent
    (folder / "binding_audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n",
                                               encoding="utf-8")
    (folder / "source_packet.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps(audit["samples"], ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
