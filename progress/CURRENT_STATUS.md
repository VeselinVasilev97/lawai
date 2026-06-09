# Current Status

**Date:** 2026-06-09  
**Stage:** Stage 1 — Knowledge Base Ingestion (file watcher)  
**Status:** NEEDS REBUILD

## Architecture decision

The original Stage 1 used SQLite + API upload. This is wrong for the real use case.

**Real architecture:**
- `data/knowledge_base/` is a watched folder — user drops PDFs in
- File watcher auto-ingests new files (no API call needed)
- Qdrant is the only storage — chunk text + metadata stored in payload
- No SQL database for documents or chunks

## What needs to be built

```
data/knowledge_base/  (watched folder)
  → file watcher detects new PDF
  → text extraction (PyMuPDF)
  → cleaning
  → chunking (size=1000, overlap=200)
  → embeddings (BAAI/bge-m3)
  → Qdrant (chunk + metadata payload)
```

## What is NOT in Stage 1

- No SQL database
- No upload API for knowledge base files
- No chat / answer generation
- No LLM
- No frontend

## Components

| Component | Status |
|-----------|--------|
| FastAPI app | ✅ done |
| SQLite + SQLAlchemy | ✅ done |
| Document upload endpoint | ✅ done |
| PDF extraction (PyMuPDF) | ✅ done |
| TXT extraction | ✅ done |
| Text cleaner | ✅ done |
| Chunker | ✅ done |
| Embeddings (bge-m3) | ✅ done |
| Qdrant vector store | ✅ done |
| Ingestion pipeline | ✅ done |
| Semantic search endpoint | ✅ done |
| Health endpoint | ✅ done |
| Tests | ✅ done |
| progress/ docs | ✅ done |

## How to run

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
uvicorn app.main:app --reload
```
