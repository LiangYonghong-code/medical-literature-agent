"""阅读卡 Word 导出的文件内容与下载交互。"""
import base64
from io import BytesIO
import re
from zipfile import ZipFile

from docx import Document
from streamlit.testing.v1 import AppTest

from src.ui.reading_card import make_reading_card, reading_card_download_html
from src.ui.word_reading_card import reading_card_docx
from test_reading_card import fixture, bound_fixture, main_fixture


def sample_card():
    result = fixture()
    result['library'] = {'name': 'Personal DOI library', 'abstract_count': 1,
                         'pmids': ['11111111'], 'version': 'fixture-content-hash'}
    result['retrieved_articles'] = [{'pmid': '11111111', 'title': 'Synthetic fixture',
                                    'doi': '10.1234/fixture', 'abstract': '(ABSTRACT TRUNCATED AT 250 WORDS)'}]
    result['disclaimer'] = 'For literature learning only.'
    return make_reading_card(result, [0, 1], 'My reading notes', '最新笔记 α β\nCompare these sources.')


def test_word_is_a_real_editable_package_with_provenance_and_failed_checks():
    card = sample_card()
    data = reading_card_docx(card)
    document = Document(BytesIO(data))
    text = '\n'.join(p.text for p in document.paragraphs)
    for value in [card['notes'], card['question'], card['answer'], 'Not in the abstract.',
                  'Overall fixture limitation.', 'verbatim_bad', 'Personal DOI library',
                  'fixture-content-hash', '10.1234/fixture', 'ABSTRACT TRUNCATED',
                  'For literature learning only.', 'Validation records']:
        assert value in text
    assert document.paragraphs[0].style.name == 'Title'
    with ZipFile(BytesIO(data)) as package:
        assert package.testzip() is None
        assert b'https://pubmed.ncbi.nlm.nih.gov/11111111/' in package.read('word/_rels/document.xml.rels')
        assert 'word/vbaProject.bin' not in package.namelist()


def test_word_download_keeps_hostile_notes_as_text_and_has_correct_file_type():
    card = sample_card()
    card['notes'] = '</script><script>alert(1)</script>\x00中文 & <text>'
    html = reading_card_download_html(card, 'docx')
    assert '</script><script>' not in html
    assert '.docx"' in html and 'wordprocessingml.document' in html
    data = base64.b64decode(re.search(r'atob\("([A-Za-z0-9+/=]+)"\)', html).group(1))
    text = '\n'.join(p.text for p in Document(BytesIO(data)).paragraphs)
    assert '</script><script>alert(1)</script>�中文 & <text>' in text


def test_word_button_uses_current_unsaved_notes_and_evidence():
    app = AppTest.from_function(main_fixture)
    app.session_state['result'] = fixture()
    app.run(timeout=30)
    app.text_area(key='reading_notes').set_value('Latest unsaved Word note 中文')
    app.text_input(key='reading_title').set_value('Fresh title')
    app.checkbox(key='reading_select_1').check()
    app.button(key='reading_download_word').click().run()
    assert not app.exception
    html = app.get('html')[0].proto.body
    data = base64.b64decode(re.search(r'atob\("([A-Za-z0-9+/=]+)"\)', html).group(1))
    text = '\n'.join(p.text for p in Document(BytesIO(data)).paragraphs)
    assert 'Latest unsaved Word note 中文' in text and 'Fresh title' in text
    assert 'Not in the abstract.' in text and 'verbatim_bad' in text
    assert 'reading_cards' not in app.session_state


def test_abstention_and_legacy_card_without_library_can_export():
    card = sample_card()
    card.update(evidence=[], library={}, sources=[], answer='Insufficient evidence.',
                answer_status='insufficient_evidence', notes='Find more papers.')
    text = '\n'.join(p.text for p in Document(BytesIO(reading_card_docx(card))).paragraphs)
    assert 'Insufficient evidence.' in text and 'No evidence selected.' in text
    assert 'Library not recorded' in text and 'Find more papers.' in text


def test_word_preserves_bound_passages_roles_and_source_offsets():
    result = bound_fixture()
    card = make_reading_card(result, [0], 'Bound card', 'Notes')
    text = '\n'.join(p.text for p in Document(BytesIO(reading_card_docx(card))).paragraphs)
    assert 'Linked answer passage: ' + result['answer'] in text
    assert 'Evidence role (model assigned): supports' in text
    assert 'Source span:' in text and 'claim_bindings' in text
    assert 'AI extracted finding' not in text


def test_word_keeps_legacy_summary_distinct_from_answer_bindings():
    text = '\n'.join(p.text for p in Document(BytesIO(reading_card_docx(sample_card()))).paragraphs)
    assert 'Legacy model summary (not an answer binding): Fixture finding.' in text
    assert 'No answer binding recorded.' in text
