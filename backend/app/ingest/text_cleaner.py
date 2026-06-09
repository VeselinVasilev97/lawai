import re
import unicodedata


def clean_text(text: str) -> str:
    """
    Clean extracted legal text.

    Conservative: preserve legal formatting and structure.
    Only removes noise that cannot carry legal meaning.
    """
    text = unicodedata.normalize("NFKC", text)

    # Strip non-printable control chars (keep \t \n \r)
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)

    # Form feeds → paragraph separator
    text = re.sub(r"\f+", "\n\n", text)

    # Collapse runs of 3+ newlines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # Repair soft-hyphenated line breaks: "необхо-\nдимо" → "необходимо"
    text = re.sub(r"-\n([а-яa-z])", r"\1", text)

    # Join lines broken mid-sentence (both sides lowercase/digit)
    text = re.sub(r"([а-яa-z,;])\n([а-яa-z])", r"\1 \2", text)

    # Collapse multiple spaces
    text = re.sub(r" {2,}", " ", text)

    lines = [line.rstrip() for line in text.split("\n")]
    return "\n".join(lines).strip()
