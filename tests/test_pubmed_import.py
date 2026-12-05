"""PubMed ingestion edge cases with local XML and no network."""
import io
import urllib.error
import urllib.parse

import pytest

from src import pubmed


XML = b'''<PubmedArticleSet>
<PubmedArticle><MedlineCitation><PMID>123</PMID><Article>
<ArticleTitle>Study of <i>aspirin</i> in adults</ArticleTitle>
<Abstract><AbstractText Label="RESULTS">A <b>quoted</b> finding.</AbstractText>
<AbstractText>Another sentence.</AbstractText></Abstract>
<Journal><Title>Fixture journal</Title><JournalIssue><PubDate><MedlineDate>2024 Jan-Feb</MedlineDate></PubDate></JournalIssue></Journal>
</Article></MedlineCitation><PubmedData><ArticleIdList><ArticleId IdType="doi">10.test/fixture</ArticleId></ArticleIdList></PubmedData></PubmedArticle>
<PubmedArticle><MedlineCitation><PMID>456</PMID><Article><ArticleTitle>No abstract</ArticleTitle></Article></MedlineCitation></PubmedArticle>
<PubmedArticle><MedlineCitation><PMID>999</PMID><Article><ArticleTitle>Unrequested</ArticleTitle><Abstract><AbstractText>Must not enter the library.</AbstractText></Abstract></Article></MedlineCitation></PubmedArticle>
</PubmedArticleSet>'''


def test_parse_pmids_deduplicates_without_extracting_ids_from_arbitrary_text():
    assert pubmed.parse_pmids("PMID: 123, 456\n123；PMID 789;") == ["123", "456", "789"]


@pytest.mark.parametrize("text", ["", " ", "0", "-123", "123.4", "123abc", "1234567890",
                                  "https://pubmed.ncbi.nlm.nih.gov/123/", "10.1/123"])
def test_invalid_input_is_rejected_before_network(text, monkeypatch):
    monkeypatch.setattr(pubmed.urllib.request, "urlopen", lambda *a, **k: pytest.fail("network must not run"))
    with pytest.raises(pubmed.PubMedImportError):
        pubmed.import_pmids(text)


def test_import_limit_applies_to_unique_ids():
    assert pubmed.parse_pmids("123 " * 60) == ["123"]
    with pytest.raises(pubmed.PubMedImportError, match="50"):
        pubmed.parse_pmids(" ".join(map(str, range(1, 52))))


def test_xml_keeps_inline_text_and_reports_missing_or_empty_records():
    report = pubmed.parse_pubmed_xml(XML, ["456", "123", "789"])
    assert report["no_abstract"] == ["456"]
    assert report["not_found"] == ["789"]
    assert [a["pmid"] for a in report["articles"]] == ["123"]
    article = report["articles"][0]
    assert article["title"] == "Study of aspirin in adults"
    assert article["abstract"] == "RESULTS: A quoted finding.\nAnother sentence."
    assert article["year"] == "2024" and article["doi"] == "10.test/fixture"


@pytest.mark.parametrize("xml", [b"not XML", b"<html/>", b"<PubmedArticleSet><ERROR>bad</ERROR></PubmedArticleSet>"])
def test_bad_upstream_response_is_not_treated_as_an_empty_library(xml):
    with pytest.raises(pubmed.PubMedImportError):
        pubmed.parse_pubmed_xml(xml, ["123"])


def test_fixed_host_batched_request_and_retry(monkeypatch):
    requests, waits = [], []
    monkeypatch.setattr(pubmed, "_pace_request", lambda: None)
    monkeypatch.setattr(pubmed.time, "sleep", waits.append)

    def fetch(request, timeout):
        requests.append(request)
        assert timeout == 20
        if len(requests) == 1:
            raise urllib.error.HTTPError(request.full_url, 429, "limited", {}, None)
        return io.BytesIO(XML)

    monkeypatch.setattr(pubmed.urllib.request, "urlopen", fetch)
    report = pubmed.import_pmids("123, 456, 123")
    assert len(requests) == 2 and waits == [1]
    assert requests[0].full_url == pubmed.EFETCH_URL
    assert urllib.parse.parse_qs(requests[0].data.decode())["id"] == ["123,456"]
    assert report["requested"] == ["123", "456"]


def test_timeout_is_bounded_and_oversized_responses_rejected(monkeypatch):
    monkeypatch.setattr(pubmed, "_pace_request", lambda: None)
    monkeypatch.setattr(pubmed.time, "sleep", lambda _: None)
    calls = []

    def fail(*args, **kwargs):
        calls.append(1)
        raise TimeoutError()

    monkeypatch.setattr(pubmed.urllib.request, "urlopen", fail)
    with pytest.raises(pubmed.PubMedImportError, match="reach PubMed"):
        pubmed.import_pmids("123")
    assert len(calls) == 3
    monkeypatch.setattr(pubmed, "MAX_RESPONSE_BYTES", 10)
    monkeypatch.setattr(pubmed.urllib.request, "urlopen", lambda *a, **k: io.BytesIO(XML))
    with pytest.raises(pubmed.PubMedImportError, match="too large"):
        pubmed.import_pmids("123")
