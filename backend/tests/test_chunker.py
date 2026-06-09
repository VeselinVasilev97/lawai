from app.ingest.chunker import chunk_text


def test_empty_text_returns_empty():
    assert chunk_text("") == []


def test_short_text_single_chunk():
    chunks = chunk_text("Hello world", chunk_size=1000, overlap=200)
    assert len(chunks) == 1
    assert chunks[0].text == "Hello world"
    assert chunks[0].index == 0
    assert chunks[0].start_char == 0


def test_long_text_produces_multiple_chunks():
    text = "Слово " * 400  # ~2 400 chars
    chunks = chunk_text(text, chunk_size=1000, overlap=200)
    assert len(chunks) >= 2


def test_chunk_indices_are_sequential():
    text = "Дума " * 600  # ~3 600 chars
    chunks = chunk_text(text, chunk_size=1000, overlap=200)
    for i, c in enumerate(chunks):
        assert c.index == i


def test_overlap_creates_char_continuation():
    text = "A" * 2000
    chunks = chunk_text(text, chunk_size=1000, overlap=200)
    assert chunks[1].start_char < chunks[0].end_char


def test_all_hashes_are_md5_hex():
    text = "Решение на съда. " * 100
    chunks = chunk_text(text, chunk_size=500, overlap=100)
    for c in chunks:
        assert isinstance(c.text_hash, str)
        assert len(c.text_hash) == 32


def test_no_empty_chunks():
    text = "\n\n".join([f"Параграф {i}" for i in range(50)])
    chunks = chunk_text(text, chunk_size=300, overlap=50)
    for c in chunks:
        assert c.text.strip() != ""
