"""BM25 与融合的纯函数单测（不加载模型、不调用 API）。"""

import pytest

from src.retrieval.bm25 import BM25Index, tokenize
from src.retrieval.hybrid import fuse_scores, minmax, top_k, merge_query_rankings
from src.retrieval.query_expansion import expand_drug_aliases, expand_query, drug_query_variants, retrieval_queries


def test_tokenize_lowercases_and_drops_stopwords():
    assert tokenize("The N-acetylcysteine and glutathione") == [
        "acetylcysteine", "glutathione"]


def test_bm25_rare_term_ranks_matching_doc_first():
    index = BM25Index([
        "glutathione depletion causes liver injury",
        "history of paracetamol and phenacetin",
        "paracetamol overdose management",
    ])
    scores = index.get_scores("glutathione")
    assert top_k(scores, 1) == [0]


def test_bm25_empty_query_returns_zeros():
    index = BM25Index(["a b c", "d e f"])
    assert index.get_scores("the and of") == [0.0, 0.0]


def test_minmax_scales_and_handles_constant():
    assert minmax([0, 5, 10]) == [0.0, 0.5, 1.0]
    assert minmax([3, 3, 3]) == [0.0, 0.0, 0.0]


def test_fuse_alpha_one_equals_dense_order():
    dense = [0.9, 0.1, 0.5]
    bm25 = [0.0, 1.0, 0.2]
    fused = fuse_scores(dense, bm25, alpha=1.0)
    assert top_k(fused, 3) == top_k(dense, 3)


def test_fuse_alpha_zero_equals_bm25_order():
    dense = [0.9, 0.1, 0.5]
    bm25 = [0.0, 1.0, 0.2]
    fused = fuse_scores(dense, bm25, alpha=0.0)
    assert top_k(fused, 3) == top_k(bm25, 3)


def test_fuse_rejects_mismatched_lengths_and_bad_alpha():
    with pytest.raises(ValueError):
        fuse_scores([1.0], [1.0, 2.0])
    with pytest.raises(ValueError):
        fuse_scores([1.0], [1.0], alpha=1.5)


def test_top_k_stable_on_ties():
    assert top_k([0.5, 0.5, 0.1], 2) == [0, 1]


def test_expand_query_fires_on_hepatotoxicity_mechanism():
    q = "What is the mechanism by which paracetamol overdose causes liver injury?"
    out = expand_query(q)
    assert out.startswith(q)
    assert "hepatotoxicity" in out
    assert "ALF" in out


def test_expand_query_no_fire_without_mechanism_word():
    # 有肝毒性词但无机制信号，不该扩（否则会误伤 Q15 这类题）
    q = "What role does glutathione depletion play in paracetamol hepatotoxicity?"
    assert expand_query(q) == q


def test_expand_query_no_fire_without_liver_word():
    # 有机制信号但无肝损伤词，不该扩（如镇痛机制）
    q = "What is the mechanism of paracetamol analgesia?"
    assert expand_query(q) == q


def test_expand_query_no_fire_without_paracetamol():
    q = "What is the mechanism by which aspirin overdose causes liver injury?"
    assert expand_query(q) == q


@pytest.mark.parametrize("name,missing", [
    ("paracetamol", "acetaminophen"), ("Acetaminophen", "paracetamol"),
    ("PARACETAMOL", "acetaminophen"),
])
def test_drug_alias_expansion_preserves_question_and_adds_only_missing_name(name, missing):
    query = f"Is there no evidence that {name} 10 mg/kg within 24 hours harms infants?"
    expanded = expand_drug_aliases(query)
    assert expanded == query + " " + missing
    assert expand_drug_aliases(expanded) == expanded
    # The actual keyword branch can now match either spelling.
    assert {"paracetamol", "acetaminophen"}.issubset(tokenize(expanded))


@pytest.mark.parametrize("query", [
    "", "How does phenacetin differ from aspirin?",
    "What is the mechanism of phenacetin-induced liver injury?",
    "Is pseudoparacetamol the same as acetaminophenlike?",
    "paracetamol (ACETAMINOPHEN): effects?",
])
def test_alias_expansion_leaves_unrelated_or_already_complete_queries_unchanged(query):
    assert expand_drug_aliases(query) == query


def test_alias_expansion_handles_punctuation_without_merging_other_drugs():
    query = "Compare (acetaminophen), phenacetin, and aspirin."
    assert expand_drug_aliases(query) == query + " paracetamol"


@pytest.mark.parametrize("name", ["paracetamol", "acetaminophen", "ACETAMINOPHEN"])
def test_separate_alias_queries_preserve_dose_negation_population_and_comparator(name):
    template = "Does {name} 10 mg/kg in infants not increase risk within 24 hours versus aspirin?"
    assert drug_query_variants(template.format(name=name)) == [
        template.format(name="paracetamol"), template.format(name="acetaminophen")]


@pytest.mark.parametrize("query", [
    "How do paracetamol and acetaminophen names differ?",
    "Compare phenacetin and aspirin.",
    "pseudoparacetamol versus acetaminophenlike", "",
])
def test_separate_alias_queries_do_not_collapse_explicit_names_or_match_substrings(query):
    assert drug_query_variants(query) == [query]


def test_merge_preserves_one_spelling_match_without_expanding_context_size():
    def docs(ids):
        return [{"pmid": p, "fused_score": 1 / i} for i, p in enumerate(ids, 1)]
    rankings = [docs("ABCDEF"), docs("ACBEFD")]
    merged = merge_query_rankings(rankings, 5)
    assert [d["pmid"] for d in merged] == list("ABCED")
    assert merged[-1]["query_ranks"] == [4, 6]
    assert merged[-1]["best_query_index"] == 0
    assert merged[-1]["fused_score"] == rankings[0][3]["fused_score"]
    assert "query_ranks" not in rankings[0][3]  # don't mutate branch results
    assert [d["pmid"] for d in merge_query_rankings(rankings[::-1], 5)] == list("ABCED")


@pytest.mark.parametrize("rankings", [
    [[{"pmid": "A"}], [{"pmid": "B"}]],
    [[{"pmid": "A"}, {"pmid": "A"}]],
])
def test_merge_rejects_missing_or_duplicate_documents(rankings):
    with pytest.raises(ValueError, match="same unique PMIDs"):
        merge_query_rankings(rankings, 5)


def test_alias_expansion_does_not_disable_existing_mechanism_expansion():
    queries = retrieval_queries("How does acetaminophen cause liver injury?", aliases=True)
    assert len(queries) == 2
    assert all("ALF" in query for query in queries)


@pytest.mark.parametrize("aliases,expand,expected_calls", [(False, True, 1), (True, True, 2), (True, False, 1)])
def test_pipeline_uses_full_branch_rankings_but_returns_only_k(aliases, expand, expected_calls):
    from src.pipeline import LiteratureQAPipeline
    pipe = LiteratureQAPipeline.__new__(LiteratureQAPipeline)
    pipe.articles = [{"pmid": str(i)} for i in range(6)]
    pipe.k = 5
    pipe.alias_expansion = aliases
    calls = []
    def score(query, k):
        calls.append((query, k))
        return pipe.articles[:k]
    pipe._retrieve_query = score
    question = "What are the metabolic pathways of acetaminophen?"
    result = pipe.retrieve(question, expand=expand)
    assert len(result) == len({d["pmid"] for d in result}) == 5
    assert [q for q, _ in calls] == retrieval_queries(question, expand=expand, aliases=aliases)
    assert len(calls) == expected_calls
    assert all(k == (6 if expected_calls == 2 else 5) for _, k in calls)
