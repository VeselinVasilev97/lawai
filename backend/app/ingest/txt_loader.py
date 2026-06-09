import logging
from pathlib import Path

logger = logging.getLogger(__name__)

_ENCODINGS = ("utf-8", "utf-8-sig", "windows-1251", "latin-1")


def extract_text_from_txt(file_path: str) -> str:
    """Load a TXT file, trying common encodings (including Bulgarian windows-1251)."""
    path = Path(file_path)
    for enc in _ENCODINGS:
        try:
            text = path.read_text(encoding=enc)
            logger.info(
                "TXT loaded: %d chars  encoding=%s  (%s)", len(text), enc, path.name
            )
            return text
        except UnicodeDecodeError:
            continue

    raise ValueError(
        f"Cannot decode {file_path} — tried encodings: {', '.join(_ENCODINGS)}"
    )
