# LAWAI — Backend (Stage 1)

Ingestion and semantic search foundation for the Bulgarian Legal AI system.

## What Stage 1 provides

```
PDF / TXT upload
  → text extraction (PyMuPDF / txt_loader)
  → cleaning (whitespace, unicode, page-break normalisation)
  → chunking (1 000 chars, 200-char overlap)
  → embeddings (BAAI/bge-m3, 1 024-dim)
  → Qdrant local vector index
  → semantic search endpoint
```

No chat, no LLM, no answer generation — those are Stage 4.

## Stack

| Component | Library |
|-----------|---------|
| API | FastAPI + Uvicorn |
| Database | SQLite via SQLAlchemy 2.0 + Alembic |
| PDF extraction | PyMuPDF |
| Embeddings | sentence-transformers (BAAI/bge-m3) |
| Vector store | Qdrant (local file mode) |
| Config | Pydantic Settings |

## Setup

```powershell
# From LAWAI root:
cd backend

python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install -e ".[dev]"
```

> BAAI/bge-m3 (~2.3 GB) is downloaded from Hugging Face on the first embed call.  
> GPU: set `EMBEDDING_DEVICE=cuda` in `.env`.

## Run

```powershell
# From backend/
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Swagger UI: http://localhost:8000/docs

## Tests

```powershell
pytest -v
```

## Environment

Copy `.env.example` to `.env` and adjust:

```powershell
Copy-Item .env.example .env
```

## Data layout

All runtime data is written to `LAWAI/data/` (one level above `backend/`):

```
LAWAI/data/
  legal_ai.db     # SQLite — documents and chunks
  raw/            # original uploaded files
  qdrant/         # Qdrant vector index files
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | DB + Qdrant + embedding model status |
| POST | `/api/v1/documents/upload` | Upload PDF or TXT → full ingestion pipeline |
| GET | `/api/v1/documents/` | List documents (`?skip=&limit=&status=`) |
| GET | `/api/v1/documents/{id}` | Get document by ID |
| GET | `/api/v1/documents/{id}/chunks` | Get all text chunks for a document |
| POST | `/api/v1/search/` | Semantic search over all indexed chunks |

## Example usage

```bash
# Upload a PDF
curl -X POST http://localhost:8000/api/v1/documents/upload \
  -F "file=@решение_123.pdf"

# List documents
curl http://localhost:8000/api/v1/documents/

# Semantic search
curl -X POST http://localhost:8000/api/v1/search/ \
  -H "Content-Type: application/json" \
  -d '{"query": "чл. 79 ЗЗД неизпълнение на договор", "top_k": 5}'
```

### Search response shape

```json
{
  "results": [
    {
      "document_id": "uuid",
      "chunk_id": "uuid",
      "chunk_index": 3,
      "score": 0.8921,
      "text": "..."
    }
  ]
}
```

## What comes next

See `progress/NEXT_TASK.md` for Stage 2 (metadata extraction) and beyond.
