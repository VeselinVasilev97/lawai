# Changelog

## [Stage 1.0] — 2026-06-02

### Added

- FastAPI app with lifespan startup (DB init + Qdrant collection)
- `app/config.py` — Pydantic Settings, reads from `backend/.env`
- `app/db.py` — SQLAlchemy engine + Base + `get_db` dependency
- `app/models.py` — `Document` and `Chunk` ORM models (Stage 1 minimal schema)
- `app/schemas.py` — Pydantic schemas for API I/O
- `app/logging_config.py` — structured stdout logging
- `app/api/health.py` — `GET /health` checks SQLite + Qdrant + embedding model
- `app/api/documents.py` — `POST /upload`, `GET /`, `GET /{id}`, `GET /{id}/chunks`
- `app/api/search.py` — `POST /api/v1/search` semantic search endpoint
- `app/ingest/pdf_loader.py` — PDF text extraction via PyMuPDF
- `app/ingest/txt_loader.py` — UTF-8 safe TXT loader with fallback encodings
- `app/ingest/text_cleaner.py` — whitespace + unicode + page-break cleanup
- `app/ingest/chunker.py` — sliding window chunker with paragraph boundary preference
- `app/ingest/pipeline.py` — orchestrates extract → clean → chunk → embed → index
- `app/rag/embeddings.py` — BAAI/bge-m3 embedding service with lazy loading + GPU support
- `app/rag/vector_store.py` — Qdrant local mode wrapper
- `app/repositories/document_repository.py`
- `app/repositories/chunk_repository.py`
- `app/services/ingestion_service.py`
- `app/services/search_service.py`
- `alembic/` — Alembic setup with initial migration
- `pyproject.toml` — dependency manifest
- `tests/test_chunker.py`
- `tests/test_text_cleaner.py`
- `tests/test_upload_validation.py`
- `progress/` — project state documentation

### Removed (from earlier incorrect draft)

- `app/api/chat.py` — Stage 4, not Stage 1
- `app/rag/answer.py` — Stage 4
- `app/rag/llm.py` — Stage 4 (Ollama)
- `app/rag/prompts.py` — Stage 4
- `app/rag/retriever.py` — merged into search_service for Stage 1 simplicity
- `app/ingest/metadata_extractor.py` — Stage 2
- `app/services/query_service.py` — replaced by search_service
- `app/services/document_service.py` — not needed in Stage 1
- `tests/test_metadata_extractor.py` — Stage 2
