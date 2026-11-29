"""BM25 与融合的纯函数单测（不加载模型、不调用 API）。"""

import pytest

from src.retrieval.bm25 import BM25Index, tokenize
from src.retrieval.hybrid import fuse_scores, minmax, top_k
from src.retrieval.query_expansion import expand_query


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
