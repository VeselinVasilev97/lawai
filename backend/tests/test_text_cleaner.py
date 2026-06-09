from app.ingest.text_cleaner import clean_text


def test_removes_null_bytes():
    result = clean_text("Hello\x00World")
    assert "\x00" not in result
    assert "Hello" in result
    assert "World" in result


def test_collapses_extra_newlines():
    result = clean_text("Line 1\n\n\n\n\nLine 2")
    assert "\n\n\n" not in result
    assert "Line 1" in result
    assert "Line 2" in result


def test_preserves_legal_abbreviations():
    text = "чл. 79, ал. 1 от ЗЗД и чл. 422 от ГПК"
    result = clean_text(text)
    assert "ЗЗД" in result
    assert "ГПК" in result
    assert "чл. 79" in result


def test_collapses_multiple_spaces():
    result = clean_text("много   празни   места")
    assert "  " not in result


def test_form_feed_becomes_paragraph():
    result = clean_text("Страница 1\fСтраница 2")
    assert "\f" not in result
    assert "Страница 1" in result
    assert "Страница 2" in result


def test_empty_string_returns_empty():
    assert clean_text("") == ""


def test_strips_leading_trailing_whitespace():
    result = clean_text("   текст   ")
    assert result == "текст"


def test_unicode_normalization():
    # NFKC should compose compatibility characters
    result = clean_text("ﬁle")  # ﬁle (fi ligature) → file
    assert "ﬁ" not in result
