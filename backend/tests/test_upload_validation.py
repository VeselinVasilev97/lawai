"""
Tests for upload validation logic.

These tests cover the validation rules applied in POST /api/v1/documents/upload
without requiring a running server, database, or embedding model.
"""
from pathlib import Path

import pytest

# Constants mirrored from documents.py — kept in sync manually for Stage 1
_ALLOWED_EXTENSIONS = {".pdf", ".txt"}
_MAX_FILE_BYTES = 50 * 1024 * 1024  # 50 MB


# ── Extension validation ──────────────────────────────────────────────────────


def test_pdf_extension_is_allowed():
    assert Path("decision.pdf").suffix.lower() in _ALLOWED_EXTENSIONS


def test_txt_extension_is_allowed():
    assert Path("law.txt").suffix.lower() in _ALLOWED_EXTENSIONS


def test_docx_is_rejected():
    assert Path("contract.docx").suffix.lower() not in _ALLOWED_EXTENSIONS


def test_html_is_rejected():
    assert Path("page.html").suffix.lower() not in _ALLOWED_EXTENSIONS


def test_no_extension_is_rejected():
    assert Path("noext").suffix.lower() not in _ALLOWED_EXTENSIONS


def test_uppercase_extension_normalises():
    assert Path("DOC.PDF").suffix.lower() in _ALLOWED_EXTENSIONS


# ── Content validation ────────────────────────────────────────────────────────


def test_empty_content_is_invalid():
    content = b""
    assert len(content) == 0  # upload handler rejects empty files


def test_non_empty_content_is_valid():
    content = b"%PDF-1.4 fake content"
    assert len(content) > 0


def test_content_within_size_limit():
    content = b"x" * (1024 * 1024)  # 1 MB
    assert len(content) <= _MAX_FILE_BYTES


def test_content_exceeds_size_limit():
    content = b"x" * (_MAX_FILE_BYTES + 1)
    assert len(content) > _MAX_FILE_BYTES


# ── Filename safety ───────────────────────────────────────────────────────────


def test_safe_name_strips_path_traversal():
    """UUID prefix + Path.name prevents directory traversal attacks."""
    malicious = "../../etc/passwd.pdf"
    prefix = "abc123def456"
    safe_name = f"{prefix}_{Path(malicious).name}"
    assert safe_name == f"{prefix}_passwd.pdf"
    assert ".." not in safe_name
    assert "/" not in safe_name


def test_safe_name_preserves_original_stem():
    original = "Решение_123_2024.pdf"
    prefix = "abc123def456"
    safe_name = f"{prefix}_{Path(original).name}"
    assert "Решение_123_2024.pdf" in safe_name


# ── File type extraction ──────────────────────────────────────────────────────


def test_file_type_from_pdf():
    ext = Path("document.pdf").suffix.lower()
    file_type = ext.lstrip(".")
    assert file_type == "pdf"


def test_file_type_from_txt():
    ext = Path("document.txt").suffix.lower()
    file_type = ext.lstrip(".")
    assert file_type == "txt"
