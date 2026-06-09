import logging
from pathlib import Path

import fitz  # PyMuPDF

logger = logging.getLogger(__name__)


def extract_text_from_pdf(file_path: str) -> str:
    """Extract and return text from a PDF. Raises FileNotFoundError or ValueError."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")

    doc = fitz.open(str(path))
    page_count = len(doc)
    pages: list[str] = []

    for i, page in enumerate(doc):
        text = page.get_text("text")
        if text.strip():
            pages.append(text)
        else:
            logger.debug(
                "Page %d/%d has no selectable text (may be image-only)", i + 1, page_count
            )

    doc.close()

    full_text = "\n\n".join(pages)
    logger.info(
        "PDF extracted: %d pages → %d chars  (%s)", page_count, len(full_text), path.name
    )
    return full_text
