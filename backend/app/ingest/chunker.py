import hashlib
import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)

_SPLIT_CANDIDATES = ["\n\n", ". ", ".\n", "! ", "? ", "; ", ", "]


@dataclass
class TextChunk:
    index: int
    text: str
    text_hash: str
    start_char: int
    end_char: int


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> list[TextChunk]:
    """
    Sliding-window character-level chunker with semantic boundary preference.

    Prefers paragraph breaks, then sentence ends, before hard-cutting at chunk_size.
    """
    if not text:
        return []

    chunks: list[TextChunk] = []
    text_len = len(text)
    start = 0
    idx = 0

    while start < text_len:
        end = min(start + chunk_size, text_len)

        if end < text_len:
            search_from = start + chunk_size // 2
            for sep in _SPLIT_CANDIDATES:
                pos = text.rfind(sep, search_from, end)
                if pos != -1:
                    end = pos + len(sep)
                    break

        chunk_str = text[start:end].strip()
        if chunk_str:
            text_hash = hashlib.md5(chunk_str.encode("utf-8")).hexdigest()
            chunks.append(TextChunk(
                index=idx,
                text=chunk_str,
                text_hash=text_hash,
                start_char=start,
                end_char=end,
            ))
            idx += 1

        if end >= text_len:
            break

        start = max(0, end - overlap)

    logger.debug(
        "Chunked %d chars → %d chunks (size=%d, overlap=%d)",
        text_len, len(chunks), chunk_size, overlap,
    )
    return chunks
