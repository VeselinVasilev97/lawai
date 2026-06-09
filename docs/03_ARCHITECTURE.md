# 03 Architecture

## High-level architecture

```text
┌─────────────────────────────────────────┐
│         KNOWLEDGE BASE (offline)        │
│                                         │
│  data/knowledge_base/  ← drop PDFs here │
│           ↓                             │
│      File Watcher                       │
│           ↓                             │
│  Text Extraction → Cleaning → Chunking  │
│           ↓                             │
│     Embedding Service                   │
│           ↓                             │
│    Qdrant (chunk + metadata payload)    │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│           USER SESSION (online)         │
│                                         │
│  User uploads document + asks question  │
│           ↓                             │
│  Extract & embed user document in-memory│
│           ↓                             │
│  Search Qdrant knowledge base           │
│           ↓                             │
│  Retriever + Reranker                   │
│           ↓                             │
│  Ollama Local LLM                       │
│           ↓                             │
│  Answer with Citations                  │
└─────────────────────────────────────────┘
```

## Two document roles

| Role | What it is | How it gets in |
|------|-----------|----------------|
| Knowledge base | Laws, court decisions, regulations — millions of PDFs | Drag and drop into `data/knowledge_base/` — file watcher auto-ingests |
| User document | A specific contract, order, or complaint the user wants analysed | Uploaded per session via API — processed in memory, not persisted |

---

# Repository Structure

```text
LAWAI/
│
├── .gitignore
├── .env.example
├── README.md
│
├── backend/
│   ├── .env
│   ├── .env.example
│   ├── alembic.ini
│   ├── pyproject.toml
│   ├── README.md
│   │
│   ├── alembic/
│   │   ├── env.py
│   │   ├── script.py.mako
│   │   └── versions/
│   │
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── logging_config.py
│   │   ├── db.py
│   │   ├── models.py
│   │   └── schemas.py
│   │
│   │   ├── api/
│   │   │   ├── health.py
│   │   │   ├── documents.py
│   │   │   ├── search.py
│   │   │   └── chat.py
│   │   │
│   │   ├── ingest/
│   │   │   ├── pdf_loader.py
│   │   │   ├── txt_loader.py
│   │   │   ├── text_cleaner.py
│   │   │   ├── chunker.py
│   │   │   ├── metadata_extractor.py
│   │   │   └── pipeline.py
│   │   │
│   │   ├── rag/
│   │   │   ├── embeddings.py
│   │   │   ├── vector_store.py
│   │   │   ├── retriever.py
│   │   │   ├── reranker.py
│   │   │   ├── llm.py
│   │   │   ├── prompts.py
│   │   │   ├── answer.py
│   │   │   └── citation_verifier.py
│   │   │
│   │   ├── services/
│   │   │   ├── ingestion_service.py
│   │   │   ├── query_service.py
│   │   │   └── document_service.py
│   │   │
│   │   └── repositories/
│   │       ├── document_repository.py
│   │       └── chunk_repository.py
│   │
│   └── tests/
│       ├── test_chunker.py
│       ├── test_text_cleaner.py
│       └── test_metadata_extractor.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── qdrant/
│   ├── embeddings/
│   └── exports/
│
├── docs/
│
├── frontend/
│
└── infrastructure/
```

---

# Mandatory Architecture Rules

These rules are mandatory and must always be respected by AI coding agents, contributors, and future developers.

## Monorepo Rules

- LAWAI is a monorepo.
- Backend, frontend, infrastructure, and documentation are separate concerns.
- Never collapse the repository into a single application structure.

## Backend Rules

- All Python backend code MUST live inside `backend/`.
- Never create Python source files in the repository root.
- Never create `app/`, `alembic/`, `tests/`, or `pyproject.toml` in the repository root.
- FastAPI must always start from:

```bash
cd backend
uvicorn app.main:app --reload
```

## Data Rules

Shared runtime data must live in the repository root under:

```text
data/
```

This includes:

```text
data/knowledge_base/   ← drop PDFs here, file watcher monitors this
data/qdrant/           ← Qdrant vector index files
data/exports/          ← optional exports
```

Backend services must reference shared storage using:

```text
../data/
```

Examples:

```python
KNOWLEDGE_BASE_PATH = "../data/knowledge_base"
QDRANT_PATH = "../data/qdrant"
```

Never create:

```text
backend/data/
backend/qdrant/
backend/storage/
```

## Documentation Rules

All project documentation must live in:

```text
docs/
```

Documentation includes:

- Product vision
- MVP stages
- Architecture
- Data pipeline
- Model strategy
- Deployment strategy
- Security requirements
- Backlog

No documentation should be stored inside backend code folders.

## Frontend Rules

Frontend code must live exclusively inside:

```text
frontend/
```

The backend must not contain frontend assets.

No React, Next.js, Vue, Angular, Tailwind, or static UI files should be placed inside backend.

## Infrastructure Rules

Infrastructure configuration must live inside:

```text
infrastructure/
```

Examples:

- Docker
- Docker Compose
- Kubernetes
- Nginx
- Traefik
- Terraform
- CI/CD pipelines

Infrastructure code must never be mixed with application code.

---

# Main Components

## FastAPI Backend

Responsible for:

- HTTP APIs
- Validation
- Authentication (future)
- Service orchestration
- Response formatting

## Storage

### Knowledge base documents

**Not stored in a database.** The folder `data/knowledge_base/` is the source of truth. PDFs live there as files.

### Chunk data

Stored exclusively in Qdrant. Each chunk point carries a payload with all needed metadata:

```json
{
  "source_file": "решение_1234.pdf",
  "chunk_index": 3,
  "text": "...",
  "court": "ВКС",
  "decision_number": "123/2023",
  "decision_date": "2023-05-12"
}
```

No SQL database is used for documents or chunks.

## Vector Database

Qdrant stores:

- embeddings
- chunk metadata
- retrieval payloads

Development:

- Qdrant local mode

Future:

- Qdrant server
- distributed deployment

## Embedding Provider

Default:

```text
BAAI/bge-m3
```

Reason:

- multilingual
- excellent retrieval quality
- strong Bulgarian language support

## LLM Provider

Default:

```text
Ollama
```

Default models:

```text
qwen3:8b
qwen3:14b
```

Future:

- vLLM
- OpenAI-compatible APIs
- enterprise deployment

---

# Design Principles

## Source of Truth

The LLM is not the source of truth.

The source of truth is:

- legal documents
- metadata
- citations
- legal references

## Traceability

Every answer must be traceable to:

- document
- chunk
- citation
- metadata

No uncited legal answers are allowed.

## Retrieval First

The system must always:

```text
Retrieve
→ Verify
→ Answer
```

Never:

```text
Generate
→ Hope it is correct
```

## Scalability

The architecture must support future integration of:

- PostgreSQL
- OpenSearch
- Knowledge Graphs
- Citation Networks
- Law Versioning
- Human Review Workflows
- Multi-Tenant SaaS
- API Access
- Fine-Tuning Pipelines

without major refactoring.

## AI Agent Rule

If an AI coding agent encounters conflicting instructions:

1. Product requirements
2. Architecture rules
3. Implementation details

The architecture rules defined in this document take precedence.
