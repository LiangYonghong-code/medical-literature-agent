"""双语界面文案的一致性检查。"""

from src.ui.i18n import STRINGS, t


def test_zh_and_en_have_same_keys():
    assert set(STRINGS["zh"]) == set(STRINGS["en"])


def test_t_formats_placeholders():
    text = t("en", "citation_summary", n=3, ok=2)
    assert "3" in text and "2" in text


def test_t_falls_back_to_key_for_unknown():
    assert t("zh", "no_such_key") == "no_such_key"
