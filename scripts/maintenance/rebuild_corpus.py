"""从 data/raw/pubmed_raw.xml 离线重建文献 JSON。

旧解析器使用 abs_el.text，漏掉了摘要内嵌标签及其后的文本。
当前解析器使用 itertext() 保留内嵌标签中的文本及其后的内容。

旧 JSON 按时间戳备份，新结果写入 data/raw/pubmed_articles.json。
pipeline 下次启动时重建索引。

用法（项目根目录下）：
    ~/venv/bin/python scripts/maintenance/rebuild_corpus.py
"""

from __future__ import annotations

import json
import shutil
import sys
import time
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.maintenance.download_pubmed import parse_article  # noqa: E402

RAW_DIR = ROOT / "data" / "raw"
XML_PATH = RAW_DIR / "pubmed_raw.xml"
JSON_PATH = RAW_DIR / "pubmed_articles.json"


def main() -> int:
    if not XML_PATH.exists():
        raise SystemExit(f"找不到原始 XML：{XML_PATH}（请先跑 scripts/maintenance/download_pubmed.py 下载）")

    old = None
    if JSON_PATH.exists():
        old = {str(a["pmid"]): a for a in json.loads(JSON_PATH.read_text(encoding="utf-8"))}

    root = ET.fromstring(XML_PATH.read_text(encoding="utf-8", errors="replace"))
    articles = [parse_article(a) for a in root.findall(".//PubmedArticle")]
    new = {a["pmid"]: a for a in articles}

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
