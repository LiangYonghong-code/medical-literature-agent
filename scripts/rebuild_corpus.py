"""从 data/raw/pubmed_raw.xml 重新解析语料，修复摘要内嵌标签导致的截断。

背景（详见 docs/corpus_abstext_fix_2026-11-18.md）：
旧 download_pubmed.py 用 abs_el.text 取摘要，遇到内嵌标签（<i>/<sub> 等）会
丢掉标签内文本和尾随文本，导致 PMID 34681816 的摘要被截断约 500 字符。

本脚本不重新下载（原始 XML 仍在），只重新解析；旧 JSON 备份保留，
新 JSON 覆盖 data/raw/pubmed_articles.json（pipeline 运行时自动重建索引）。

用法（项目根目录下）：
    ~/venv/bin/python scripts/rebuild_corpus.py
"""

from __future__ import annotations

import json
import shutil
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from download_pubmed import parse_article  # noqa: E402

RAW_DIR = ROOT / "data" / "raw"
XML_PATH = RAW_DIR / "pubmed_raw.xml"
JSON_PATH = RAW_DIR / "pubmed_articles.json"


def main() -> int:
    if not XML_PATH.exists():
        raise SystemExit(f"找不到原始 XML：{XML_PATH}（请先跑 download_pubmed.py 下载）")

    old = None
    if JSON_PATH.exists():
        old = {str(a["pmid"]): a for a in json.loads(JSON_PATH.read_text(encoding="utf-8"))}

    root = ET.fromstring(XML_PATH.read_text(encoding="utf-8", errors="replace"))
    articles = [parse_article(a) for a in root.findall(".//PubmedArticle")]
    new = {a["pmid"]: a for a in articles}

    # 版本化备份旧 JSON（带时间戳，避免覆盖历史快照）
    if old is not None:
        stamp = time.strftime("%Y%m%d-%H%M%S")
        backup = RAW_DIR / f"pubmed_articles.before_abstext_fix_{stamp}.json"
        shutil.copy2(JSON_PATH, backup)

        changed = []
        for pmid, a in new.items():
            o = old.get(pmid)
            if o is None:
                changed.append((pmid, "新增"))
            elif o["abstract"].strip() != a["abstract"].strip() or \
                 o["title"].strip() != a["title"].strip():
                changed.append((pmid, f"摘要 {len(o['abstract'])}->{len(a['abstract'])} 字符"))
        print(f"备份旧 JSON -> {backup.name}")
        print(f"共解析 {len(new)} 篇；与旧版不一致的 PMID：{len(changed)} 篇")
        for pmid, desc in changed:
            print(f"  - {pmid}: {desc}")
    else:
        print(f"首次解析 {len(new)} 篇")

    JSON_PATH.write_text(json.dumps(articles, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"新语料已写入 {JSON_PATH}（pipeline 下次 init 会自动用新语料重建索引）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
