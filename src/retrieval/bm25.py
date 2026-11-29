"""基于 rank-bm25 的关键词检索，自行分词和去停用词，保留 no/not 等否定词。"""

from __future__ import annotations

import re

from rank_bm25 import BM25Okapi

_TOKEN_RE = re.compile(r"[a-z0-9]+")

_STOPWORDS = frozenset("""a an the and or of in on for to with without by from as at is are was
were be been being this that these those it its their there which who whom whose what when
where why how but if then than so such can could may might should would will do does did have
has had also more most less least very much many few some any all each other into over under
between among during after before while because however therefore thus we our they them he she
his her you your i me my""".split())


def tokenize(text: str) -> list[str]:
    """小写化、按非字母数字切分、去停用词和单字符。"""
    return [w for w in _TOKEN_RE.findall((text or "").lower())
            if w not in _STOPWORDS and len(w) > 1]


class BM25Index:
    """在给定文本集合上建 BM25 索引，get_scores 返回每篇文档的分数。"""

    def __init__(self, texts: list[str], k1: float = 1.5, b: float = 0.75):
        self.doc_tokens = [tokenize(t) for t in texts]
        self.n = len(self.doc_tokens)
        # rank-bm25 在空语料/全空文档上会除零；这两种情况直接返回全零。
        self._index = None
        if self.n and any(self.doc_tokens):
            self._index = BM25Okapi(self.doc_tokens, k1=k1, b=b)

    def get_scores(self, query: str) -> list[float]:
        """返回与文档顺序一致的 BM25 分数（越高越相关）。"""
        if self._index is None:
            return [0.0] * self.n
        scores = self._index.get_scores(tokenize(query))
        return [float(x) for x in scores]
