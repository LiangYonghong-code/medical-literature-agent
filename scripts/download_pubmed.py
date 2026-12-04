"""从 PubMed 下载文献摘要到 data/raw/

用法（在项目根目录，用 venv 的 python）：
    .venv\\Scripts\\python.exe scripts\\download_pubmed.py
    .venv\\Scripts\\python.exe scripts\\download_pubmed.py --query "aspirin AND toxicity" --max 100

零依赖，只用标准库（urllib + xml.etree）。
通过 NCBI E-utilities 官方 API：
    esearch 先搜 PMID，efetch 再按 PMID 批量取摘要。
"""
import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

# 项目根目录（本文件在 scripts/ 下，父目录即项目根）
ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"


def http_get(url: str, timeout: int = 30) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "pharma-agent/0.1 (learning project)"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


def esearch_pmids(query: str, retmax: int, sort: str) -> list[str]:
    """搜索 PubMed，返回 PMID 列表。"""
    params = urllib.parse.urlencode(
        {"db": "pubmed", "term": query, "retmax": retmax, "retmode": "json", "sort": sort}
    )
    data = json.loads(http_get(f"{BASE}/esearch.fcgi?{params}"))
    idlist = data.get("esearchresult", {}).get("idlist", [])
    print(f"esearch 命中 {data.get('esearchresult', {}).get('count', '?')} 篇，取前 {len(idlist)} 篇")
    return idlist


def efetch_xml(pmids: list[str]) -> str:
    """按 PMID 列表批量获取 XML（一次 ≤200 篇，这里最多几十篇没问题）。"""
    ids = ",".join(pmids)
    params = urllib.parse.urlencode(
        {"db": "pubmed", "id": ids, "rettype": "abstract", "retmode": "xml"}
    )
    return http_get(f"{BASE}/efetch.fcgi?{params}")


def parse_article(article: ET.Element) -> dict:
    """把一个 <PubmedArticle> 解析成扁平 dict。字段缺失时给空串，不抛异常。

    注意：摘要/标题里常含内嵌标签（斜体 <i>、下标 <sub> 等），
    `el.text` 只返回第一个子节点之前的文本，会丢掉标签内文本和尾随文本。
    必须用 `"".join(el.itertext())` 收集完整文字（见 corpus_abstext_fix 修复记录）。
    """
    def find_text(parent, path, default=""):
        el = parent.find(path)
        if el is None:
            return default
        text = "".join(el.itertext()).strip()
        return text or default

    pmid = find_text(article, ".//PMID")
    title = find_text(article, ".//ArticleTitle")

    # 摘要：可能有多个 AbstractText 段落，用换行拼接
    abstracts = []
    for abs_el in article.findall(".//Abstract/AbstractText"):
        label = abs_el.get("Label")
        text = "".join(abs_el.itertext()).strip()
        abstracts.append(f"{label}: {text}" if label else text)
    abstract = "\n".join(abstracts)

    # 作者：取前 5 位，格式 "LastName FI"
    authors = []
    for a in article.findall(".//AuthorList/Author")[:5]:
        last = find_text(a, "./LastName")
        fore = find_text(a, "./ForeName")
        if last:
            authors.append(f"{fore} {last}".strip() if fore else last)
    # 集体作者（如研究组）兜底
    if not authors:
        authors = [find_text(a, "./CollectiveName") for a in article.findall(".//AuthorList/Author") if a.find("./CollectiveName") is not None]

    journal = find_text(article, ".//Journal/Title")
    year = find_text(article, ".//JournalIssue/PubDate/Year")

    # DOI 可能来自 ELocationID 或 ArticleIdList
    doi = ""
    for el in article.findall(".//ELocationID"):
        if el.get("EIdType") == "doi":
            doi = (el.text or "").strip()
    if not doi:
        doi = find_text(article, ".//ArticleId[@IdType='doi']")

    pub_types = [pt.text for pt in article.findall(".//PublicationType") if pt.text]

    return {
        "pmid": pmid,
        "title": title,
        "abstract": abstract,
        "authors": authors,
        "journal": journal,
        "year": year,
        "doi": doi,
        "publication_types": pub_types,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="下载 PubMed 摘要")
    parser.add_argument("--query", default="acetaminophen OR paracetamol",
                        help="PubMed 检索式（默认：acetaminophen OR paracetamol）")
    parser.add_argument("--max", type=int, default=50, help="下载篇数（默认 50）")
    parser.add_argument("--sort", default="relevance", choices=["relevance", "pub_date"],
                        help="排序：relevance=相关度 / pub_date=最新")
    args = parser.parse_args()

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    pmids = esearch_pmids(args.query, args.max, args.sort)
    if not pmids:
        print("❌ 没有搜到任何 PMID，请检查检索式")
        sys.exit(1)

    time.sleep(0.4)  # 无 API key 时限流 3 次/秒，稳妥起见加个间隔

    xml_text = efetch_xml(pmids)
    root = ET.fromstring(xml_text)
    articles = [parse_article(a) for a in root.findall(".//PubmedArticle")]

    # 保存 JSON（供后续切分、检索使用）
    out_json = RAW_DIR / "pubmed_articles.json"
    out_json.write_text(json.dumps(articles, ensure_ascii=False, indent=2), encoding="utf-8")

    # 同时保存原始 XML（保留证据原文，便于追溯）
    out_xml = RAW_DIR / "pubmed_raw.xml"
    out_xml.write_text(xml_text, encoding="utf-8")

    print(f"✅ 成功解析 {len(articles)} 篇，已保存到：")
    print(f"   {out_json}")
    print(f"   {out_xml}")
    if articles:
        print("\n前 3 篇标题预览：")
        for a in articles[:3]:
            print(f"   [{a['pmid']}] {a['title'][:80]} ({a['year']})")


if __name__ == "__main__":
    main()
