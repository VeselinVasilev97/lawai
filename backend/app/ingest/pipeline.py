import logging
from pathlib import Path

from app.config import settings
from app.ingest.chunker import chunk_text
from app.ingest.pdf_loader import extract_text_from_pdf
from app.ingest.text_cleaner import clean_text
from app.ingest.txt_loader import extract_text_from_txt

logger = logging.getLogger(__name__)

_MIN_TEXT_LENGTH = 50
_SUPPORTED = {".pdf", ".txt"}


def ingest_file(file_path: str) -> int:
    """
    Extract → clean → chunk → embed → upsert to Qdrant.
    Returns number of chunks indexed.
    """
    path = Path(file_path)
    ext = path.suffix.lower()

    if ext not in _SUPPORTED:
        raise ValueError(f"Unsupported file type: {ext!r}")

    logger.info("Ingesting: %s", path.name)

    # 1. Extract
    if ext == ".pdf":
        raw_text = extract_text_from_pdf(file_path)
    else:
        raw_text = extract_text_from_txt(file_path)

    if len(raw_text.strip()) < _MIN_TEXT_LENGTH:
        raise ValueError(
            f"Extracted text too short — {path.name} may be image-only or corrupt."
        )

    # 2. Clean
    cleaned = clean_text(raw_text)

    # 3. Chunk
    chunks = chunk_text(cleaned, settings.chunk_size, settings.chunk_overlap)
    logger.info("Generated %d chunks from %s", len(chunks), path.name)

    # 4. Embed
    from app.rag.embeddings import get_embedding_service
    embeddings = get_embedding_service().embed([c.text for c in chunks])

    # 5. Upsert to Qdrant
    payloads = [
        {
            "source_file": path.name,
            "chunk_index": c.index,
            "text": c.text,
        }
        for c in chunks
    ]

    from app.rag.vector_store import get_vector_store
    get_vector_store().upsert(embeddings, payloads)
    logger.info("Indexed %d vectors from %s", len(chunks), path.name)

    return len(chunks)
