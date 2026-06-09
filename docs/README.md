# Bulgarian Legal AI MVP

Professional MVP plan for a local-first Bulgarian legal RAG system.

This documentation package is designed to be given to Claude Code or another coding agent to generate the first working version of the Python backend and model integration.

## What this project builds

A local application that can:

1. Ingest Bulgarian legal documents in PDF/TXT format.
2. Extract and clean text.
3. Extract basic legal metadata.
4. Chunk documents for retrieval.
5. Generate multilingual embeddings.
6. Store metadata, text chunks, and vectors.
7. Retrieve relevant passages for a legal question.
8. Ask a local LLM to answer only from retrieved sources.
9. Return citations to the source documents.

## Recommended MVP stack

- Python 3.11+
- FastAPI
- SQLite for Stage 1
- PostgreSQL from Stage 3
- SQLAlchemy + Alembic
- Qdrant local/server for vector storage
- BAAI/bge-m3 for embeddings
- Ollama for local LLM serving
- Qwen 3 8B or Qwen 2.5 7B Instruct for MVP generation
- PyMuPDF for PDF text extraction
- Docker Compose included, optional at first, useful later

## Documentation files

- `01_PRODUCT_VISION.md` — product vision and success criteria
- `02_MVP_STAGES.md` — staged implementation plan
- `03_ARCHITECTURE.md` — system architecture
- `04_DATA_PIPELINE.md` — ingestion, parsing, metadata, OCR strategy
- `05_RAG_PIPELINE.md` — retrieval and answer generation pipeline
- `06_METADATA_SCHEMA.md` — document/chunk/legal metadata schema
- `07_MODEL_STRATEGY.md` — local LLM and embedding model choices
- `08_EVALUATION.md` — how to measure answer quality and legal reliability
- `09_DEPLOYMENT_AND_DOCKER.md` — local, Docker, and future server deployment
- `10_SECURITY_AND_LEGAL.md` — safety, privacy, legal constraints
- `11_CLAUDE_CODE_PROMPT.md` — master prompt for Claude Code
- `12_BACKLOG.md` — implementation backlog
- `.env.example` — configuration template

## Stage 1 target

A working local backend where you can upload documents and ask questions with source citations.

