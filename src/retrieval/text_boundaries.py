"""Conservative English sentence/paragraph offsets, without rewriting source text.

Single newlines may be layout wrapping. Blank lines and recognized structured
abstract headings are paragraph signals. Abbreviation handling is heuristic;
ambiguous abbreviations and lost PDF layout cannot be resolved universally.
"""
import re


_TITLES = {"dr", "prof", "mr", "mrs", "ms", "sr", "jr", "st"}
_CONTINUATIONS = {"e.g", "i.e", "vs", "cf"}
_REFERENCES = {"fig", "figs", "eq", "eqs", "ref", "refs", "vol", "no", "nos", "p", "pp"}
_SENTENCE_STARTERS = {"The", "This", "That", "These", "Those", "However", "Nevertheless",
                      "Therefore", "Thus", "We", "Our", "It", "In", "Results", "Conclusions"}
_HEADING = re.compile(
    r"(?im)^[ \t]*(?:background|objectives?|aims?|methods?|materials and methods|"
    r"results?|conclusions?|discussion|limitations?|search strategy|selection criteria|"
    r"data collection and analysis|main results|authors['’] conclusions)\s*:")


def _abbreviation_continues(text, period, following):
    # Only the token immediately before this period is needed for most guards.
    # Avoid repeatedly searching the entire document prefix at every sentence.
    start = period - 1
    while start >= 0 and not text[start].isspace():
        start -= 1
    prefix = text[start + 1:period + 1]
    match = re.search(r"([A-Za-z]+(?:\.[A-Za-z]+)*)\.$", prefix)
    if not match:
        return False
    token = match.group(1)
    word = re.match(r"[\"'“‘(\[]*([\w-]+)", following)
    next_word = word.group(1) if word else ""
    lowered = token.lower()
    if lowered in _TITLES | _CONTINUATIONS:
        return True
    if lowered in _REFERENCES and re.match(r"(?:[A-Za-z]?\d|[IVXLCDM]+\b)", next_word):
        return True
    # Initials in names: A. Smith / J. R. Smith. Do not suppress the pronoun I.
    if len(token) == 1 and token.isupper() and token != "I" and next_word[:1].isupper():
        return True
    author_abbreviation = lowered == "al" and re.search(
        r"\bet\s+al\.$", text[:period + 1], flags=re.IGNORECASE)
    if author_abbreviation or "." in token:
        # Allows an explicit new sentence after an acronym, rather than masking
        # every dotted abbreviation unconditionally.
        return next_word not in _SENTENCE_STARTERS
    return False


def sentence_boundaries(text):
    """Return sorted offsets at starts of subsequent units; preserve all bytes.

    Blank-line and heading boundaries take precedence over abbreviation guards.
    A single unpunctuated newline is treated as soft wrapping. No guessed
    dehyphenation or whitespace normalization is applied to the source.
    """
    boundaries = {m.end() for m in re.finditer(r"(?:\r?\n)[ \t]*(?:\r?\n)(?:[ \t\r\n]*)", text)}
    boundaries.update(m.start() for m in _HEADING.finditer(text) if m.start() > 0)
    for match in re.finditer(r"([.!?])[\"'”’\)\]]*\s+(?=\S)", text):
        punctuation = match.start(1)
        if match.group(1) == "." and _abbreviation_continues(text, punctuation, text[match.end():]):
            continue
        boundaries.add(match.end())
    return sorted(b for b in boundaries if 0 < b < len(text))
