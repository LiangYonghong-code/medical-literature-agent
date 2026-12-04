"""Boundary contracts independent of dev questions and ranking metrics."""
import pytest
from src.retrieval.text_boundaries import sentence_boundaries


def units(text):
    edges = [0, *sentence_boundaries(text), len(text)]
    return [text[a:b].strip() for a, b in zip(edges, edges[1:])]


@pytest.mark.parametrize("sentence", [
    "Dr. Smith recorded no benefit.", "Prof. Jones recorded no benefit.",
    "A. Smith and J. R. Jones recorded no benefit.",
    "The control, e.g. Group B, did not improve.",
    "The comparator, i.e. Group B, did not improve.",
    "Alpha vs. Beta was the comparison.", "See Fig. S2 for details.",
    "See Eq. 4 and Ref. 12 for details.", "No. 5 was excluded.",
    "Smith et al. reported no benefit.", "An i.v. infusion was recorded.",
    "The U.S. population was studied.", "The value was 0.29 mg/kg, not 0.94 mg/kg.",
    "The participants received\nno benefit under the recorded conditions.",
    "The participants received\r\nno benefit under the recorded conditions.",
])
def test_internal_abbreviations_numbers_and_soft_wraps_are_not_boundaries(sentence):
    assert units(sentence + " The next observation differed.") == [sentence, "The next observation differed."]


@pytest.mark.parametrize("text,expected", [
    ("Smith et al. The next study differed.", ["Smith et al.", "The next study differed."]),
    ("Work was in the U.S. However, follow-up was limited.", ["Work was in the U.S.", "However, follow-up was limited."]),
    ("No. There was no benefit.", ["No.", "There was no benefit."]),
    ('They wrote "No benefit." The next study differed.', ['They wrote "No benefit."', "The next study differed."]),
    ("No benefit (p = 0.29). the next observation differed.", ["No benefit (p = 0.29).", "the next observation differed."]),
    ("Was there benefit? No! Further work is needed.", ["Was there benefit?", "No!", "Further work is needed."]),
    ("First paragraph\n\nSecond paragraph", ["First paragraph", "Second paragraph"]),
    ("First paragraph\r\n \t\r\nSecond paragraph", ["First paragraph", "Second paragraph"]),
    ("METHODS: Adults were included\nRESULTS: No benefit", ["METHODS: Adults were included", "RESULTS: No benefit"]),
    ("BACKGROUND:\nLong background text\nMETHODS:\nAdults were included", ["BACKGROUND:\nLong background text", "METHODS:\nAdults were included"]),
    ("An abbreviation Dr.\n\nA new paragraph", ["An abbreviation Dr.", "A new paragraph"]),
])
def test_real_sentence_and_structural_boundaries_are_retained(text, expected):
    assert units(text) == expected


def test_offsets_preserve_original_source_including_whitespace():
    text = '  Dr. Jones reported 0.29.\r\n\r\nRESULTS: "No benefit."\nThe study ended.  '
    boundaries = sentence_boundaries(text)
    assert boundaries == sorted(set(boundaries))
    edges = [0, *boundaries, len(text)]
    assert "".join(text[a:b] for a, b in zip(edges, edges[1:])) == text
