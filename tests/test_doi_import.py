"""Exact DOI provenance and failure handling, independent of the public network."""
import io
import urllib.parse

import pytest

from src import pubmed


def record(pmid, doi, abstract="Evidence text."):
    return f'''<PubmedArticle><MedlineCitation><PMID>{pmid}</PMID><Article>
<ArticleTitle>Fixture {pmid}</ArticleTitle><ELocationID EIdType="doi">{doi}</ELocationID>
<Abstract><AbstractText>{abstract}</AbstractText></Abstract></Article></MedlineCitation>
</PubmedArticle>'''


def responses(monkeypatch, ids, records):
    requests = []
    monkeypatch.setattr(pubmed, "_pace_request", lambda: None)

    def fetch(request, timeout):
        requests.append(request)
        if request.full_url == pubmed.ESEARCH_URL:
            xml = f'<eSearchResult><Count>{len(ids)}</Count><IdList>'
            xml += ''.join(f'<Id>{p}</Id>' for p in ids) + '</IdList></eSearchResult>'
        else:
            assert request.full_url == pubmed.EFETCH_URL
            xml = '<PubmedArticleSet>' + ''.join(records) + '</PubmedArticleSet>'
        return io.BytesIO(xml.encode())

    monkeypatch.setattr(pubmed.urllib.request, "urlopen", fetch)
    return requests


def test_mixed_input_and_resolver_urls_normalize_and_deduplicate():
    assert pubmed.parse_identifiers('PMID: 123,456;123\nDOI: 10.1234/AbC\nhttps://doi.org/10.1234/abc\nhttps://dx.doi.org/10.5678/Other') == (
        ['123', '456'], ['10.1234/abc', '10.5678/other'])
    assert pubmed.parse_identifiers('10.1234/abc;10.5678/other') == ([], ['10.1234/abc', '10.5678/other'])
    assert pubmed.parse_identifiers('10.1234/a;b(c)') == ([], ['10.1234/a;b(c)'])


@pytest.mark.parametrize('text', ['', 'PMC10008588', 'https://example.com/10.1234/a',
                                  '10.1234/', '10.1234/x" OR all[filter]',
                                  'https://doi.org@evil.example/10.1234/a', '10.1234/x*'])
def test_bad_identifiers_never_reach_network(text, monkeypatch):
    monkeypatch.setattr(pubmed.urllib.request, 'urlopen', lambda *a, **k: pytest.fail('network'))
    with pytest.raises(pubmed.PubMedImportError):
        pubmed.import_identifiers(text)


def test_identifier_limit_before_network():
    with pytest.raises(pubmed.PubMedImportError, match='50'):
        pubmed.parse_identifiers('\n'.join(f'10.1234/p{i}' for i in range(51)))
    assert pubmed.parse_identifiers('10.1234/a\n' * 55) == ([], ['10.1234/a'])


def test_doi_and_pmid_same_article_not_duplicated_and_wrong_matches_excluded(monkeypatch):
    requests = responses(monkeypatch, ['123', '999'], [record('123', '10.1234/ABC'), record('999', '10.1234/different')])
    report = pubmed.import_identifiers('123\nhttps://doi.org/10.1234/abc')
    assert [a['pmid'] for a in report['articles']] == ['123']
    assert report['requested'] == ['123']
    assert report['doi_matches'] == {'10.1234/abc': ['123']}
    assert report['unmatched_dois'] == []
    assert len(requests) == 2
    params = urllib.parse.parse_qs(requests[0].data.decode())
    assert params['term'] == ['"10.1234/abc"[aid]']
    assert requests[0].full_url == pubmed.ESEARCH_URL  # Never fetch doi.org.


def test_partial_resolution_and_no_abstract_have_distinct_reports(monkeypatch):
    responses(monkeypatch, ['123', '456'], [record('123', '10.1234/a'), record('456', '10.1234/b', '')])
    report = pubmed.import_identifiers('10.1234/a\n10.1234/b\n10.1234/missing\n789')
    assert [a['pmid'] for a in report['articles']] == ['123']
    assert report['no_abstract'] == ['456']
    assert report['not_found'] == ['789']
    assert report['unmatched_dois'] == ['10.1234/missing']
    assert report['doi_matches']['10.1234/b'] == ['456']


def test_empty_doi_lookup_does_not_fetch_unrelated_papers(monkeypatch):
    requests = responses(monkeypatch, [], [])
    report = pubmed.import_identifiers('10.1234/missing')
    assert report['articles'] == [] and report['unmatched_dois'] == ['10.1234/missing']
    assert len(requests) == 1


@pytest.mark.parametrize('xml', [b'bad', b'<html/>', b'<eSearchResult><ERROR>failed</ERROR></eSearchResult>',
    b'<eSearchResult><Count>1</Count><IdList/></eSearchResult>',
    b'<eSearchResult><Count>251</Count><IdList/></eSearchResult>'])
def test_broken_or_truncated_doi_lookup_raises(monkeypatch, xml):
    monkeypatch.setattr(pubmed, '_request_xml', lambda *a: xml)
    with pytest.raises(pubmed.PubMedImportError):
        pubmed.import_identifiers('10.1234/a')
