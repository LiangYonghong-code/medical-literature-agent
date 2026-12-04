"""Experimental long-abstract splitters; not wired into the default pipeline.

Keep exact character spans and titles. Only documents exceeding model_limit are
split. Count tokens with the actual embedding tokenizer, including special tokens.
"""
from bisect import bisect_left
import re


def chunk_article(article, tokenizer, *, strategy, model_limit=512,
                  chunk_limit=384, overlap=64):
    if strategy not in {"token", "sentence"}:
        raise ValueError("strategy must be token or sentence")
    if not 0 <= overlap < chunk_limit <= model_limit:
        raise ValueError("Require 0 <= overlap < chunk_limit <= model_limit")
    title, abstract = article["title"], article["abstract"]
    prefix = title + " "
    def count(text):
        return len(tokenizer(text, truncation=False)["input_ids"])
    original = prefix + abstract
    def record(start, end, index, boundary):
        text = prefix + abstract[start:end]
        return {"pmid": str(article["pmid"]), "chunk_id": f"{article['pmid']}:{index}",
                "start_char": start, "end_char": end, "text": text,
                "token_count": count(text), "boundary": boundary}
    if count(original) <= model_limit:
        return [record(0, len(abstract), 0, "unchanged")]
    if count(prefix) >= chunk_limit:
        raise ValueError("Title alone exhausts the chunk token budget")
    offsets = tokenizer(abstract, add_special_tokens=False, truncation=False,
                        return_offsets_mapping=True)["offset_mapping"]
    if not offsets:
        raise ValueError("Oversized document has no splittable abstract tokens")
    starts = [a for a, b in offsets]
    # Heuristic sentence/paragraph boundaries, not a biomedical sentence parser.
    # Decimals such as 0.29 have no following whitespace and are not split here.
    boundaries = [m.end() for m in re.finditer(r"(?<=[.!?])\s+(?=[A-Z])|\n+", abstract)]
    capacity = chunk_limit - count(prefix)
    if overlap >= capacity:
        raise ValueError("Overlap must leave room for new abstract tokens")
    chunks, start = [], 0
    while start < len(abstract):
        token_start = bisect_left(starts, start)
        token_end = min(token_start + capacity, len(offsets))
        def end_char(i):
            return starts[i] if i < len(starts) else len(abstract)
        end = end_char(token_end)
        # Retokenizing a substring can change WordPiece boundaries: verify the
        # complete title+span, rather than trusting an additive length estimate.
        while token_end > token_start and count(prefix + abstract[start:end]) > chunk_limit:
            token_end -= 1
            end = end_char(token_end)
        if token_end <= token_start:
            raise ValueError("Cannot fit the next abstract token with its title")
        boundary = "token"
        if strategy == "sentence":
            choices = [b for b in boundaries if starts[token_start] < b <= end]
            if end == len(abstract):
                boundary = "document_end"
            elif choices:
                end = choices[-1]
                token_end = bisect_left(starts, end)
                boundary = "sentence"
            else:
                boundary = "long_sentence_token_fallback"
        chunk = record(start, end, len(chunks), boundary)
        assert chunk["token_count"] <= chunk_limit and end > start
        chunks.append(chunk)
        if end == len(abstract):
            break
        next_token = max(token_start + 1, token_end - overlap)
        next_start = starts[next_token]
        if strategy == "sentence" and boundary == "sentence":
            # Repeat complete trailing sentences only, up to the overlap budget.
            choices = [b for b in boundaries if next_start <= b < end and b > start]
            next_start = choices[0] if choices else end
        assert start < next_start <= end
        start = next_start
    # Exact source coverage, including whitespace: no gaps, no text rewriting.
    covered = 0
    for chunk in chunks:
        assert chunk["start_char"] <= covered
        covered = max(covered, chunk["end_char"])
    assert covered == len(abstract)
    return chunks
