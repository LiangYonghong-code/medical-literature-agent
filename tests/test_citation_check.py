from src.evaluation.citation_check import check_citations, extract_citations


def test_extract_various_formats():
    answer = "Claim A (PMID: 11111111). Claim B (PMID 22222222). Claim C（PMID：33333333）."
    assert extract_citations(answer) == ["11111111", "22222222", "33333333"]


def test_extract_dedup_preserves_order():
    answer = "(PMID: 11111111) ... (PMID: 22222222) ... (PMID: 11111111)"
    assert extract_citations(answer) == ["11111111", "22222222"]


def test_grouped_pmids_are_all_checked():
    answer = "(PMIDs: 11111111, 22222222; 33333333) and (PMID：11111111)."
    assert extract_citations(answer) == ["11111111", "22222222", "33333333"]


def test_does_not_extract_partial_long_numbers_or_unlabelled_numbers():
    assert extract_citations("PMID: 1234567890 and 12345678 participants.") == []


def test_all_valid():
    r = check_citations("A (PMID: 11111111). B (PMID: 22222222).",
                        retrieved_pmids=["11111111", "22222222", "33333333"],
                        corpus_pmids=["11111111", "22222222", "33333333"])
    assert r["valid"] == ["11111111", "22222222"]
    assert r["fabricated"] == []
    assert r["citation_accuracy"] == 1.0


def test_fabricated_and_not_retrieved():
    r = check_citations("A (PMID: 11111111). B (PMID: 44444444). C (PMID: 33333333).",
                        retrieved_pmids=["11111111", "22222222"],
                        corpus_pmids=["11111111", "22222222", "33333333"])
    assert r["valid"] == ["11111111"]
    assert r["in_corpus_not_retrieved"] == ["33333333"]
    assert r["fabricated"] == ["44444444"]
    assert r["citation_accuracy"] == 1 / 3
    assert r["fabrication_rate"] == 1 / 3


def test_no_citation_is_none_not_zero():
    r = check_citations("No citations here.", retrieved_pmids=[], corpus_pmids=[])
    assert r["n_cited"] == 0
    assert r["citation_accuracy"] is None
    assert r["fabrication_rate"] is None
