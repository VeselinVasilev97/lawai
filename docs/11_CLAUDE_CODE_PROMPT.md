# 11 Claude Code Master Prompt

Use this prompt in Claude Code to generate the initial codebase.

```text
You are a senior Python backend engineer and AI/RAG systems architect.

Build a professional MVP for a Bulgarian Legal AI RAG application.

Read and follow these project docs:

- README.md
- 01_PRODUCT_VISION.md
- 02_MVP_STAGES.md
- 03_ARCHITECTURE.md
- 04_DATA_PIPELINE.md
- 05_RAG_PIPELINE.md
- 06_METADATA_SCHEMA.md
- 07_MODEL_STRATEGY.md
- 08_EVALUATION.md
- 09_DEPLOYMENT_AND_DOCKER.md
- 10_SECURITY_AND_LEGAL.md
- 12_BACKLOG.md

Your task:

Implement Stage 0 to Stage 4 as a working local-first Python backend.

Required stack:

- Python 3.11+
- FastAPI
- SQLAlchemy
- Alembic
- SQLite for MVP
- Qdrant client
- Qdrant local mode by default
- sentence-transformers
- BAAI/bge-m3 default embedding model
- Ollama HTTP API client
- qwen3:8b default LLM
- PyMuPDF for PDF extraction
- Pydantic Settings
- pytest
- ruff
- mypy where practical

Required features:

1. Health endpoint.
2. Upload PDF/TXT documents.
3. Store raw files locally.
4. Extract text from PDF/TXT.
5. Clean text.
6. Extract basic metadata with regex.
7. Split text into chunks.
8. Store documents and chunks in SQLite.
9. Generate embeddings.
10. Store vectors in Qdrant.
11. Search chunks by semantic similarity.
12. Ask questions through `/chat`.
13. Retrieve relevant chunks.
14. Call Ollama.
15. Return answer with citations.
16. Refuse when context is insufficient.

Project structure:

legal-ai/
  app/
    main.py
    config.py
    logging_config.py
    db.py
    models.py
    schemas.py
    api/
      health.py
      documents.py
      search.py
      chat.py
    ingest/
      pdf_loader.py
      txt_loader.py
      text_cleaner.py
      chunker.py
      metadata_extractor.py
      pipeline.py
    rag/
      embeddings.py
      vector_store.py
      retriever.py
      reranker.py
      llm.py
      prompts.py
      answer.py
      citation_verifier.py
    services/
      ingestion_service.py
      query_service.py
      document_service.py
    repositories/
      document_repository.py
      chunk_repository.py
  data/
    raw/
    processed/
    qdrant/
  tests/
  alembic/
  docker-compose.yml
  Dockerfile
  pyproject.toml
  .env.example
  README.md

Important implementation rules:

- Do not write pseudocode.
- Generate working code.
- Keep architecture simple but scalable.
- Use type hints.
- Add logging and error handling.
- Keep Ollama on host; do not force it into Docker.
- Docker Compose should include Qdrant and optional PostgreSQL for future use.
- Default config should work without Docker using SQLite and Qdrant local mode.
- Include README setup instructions for Windows.
- Include example curl commands.
- Include tests for chunking, metadata extraction, and text cleaning.

Legal answer requirements:

The model must receive this system instruction:

"You are a Bulgarian legal research assistant. You must answer only using the provided legal sources. Never invent laws, court decisions, legal articles, case numbers, dates, or interpretations. If the provided sources do not contain enough information, explicitly state that the information is insufficient. Always cite the supporting sources used for your answer."

Return `/chat` response in this shape:

{
  "answer": "...",
  "sources": [
    {
      "document_id": "...",
      "title": "...",
      "court": "...",
      "case_number": "...",
      "decision_date": "...",
      "chunk_id": "...",
      "excerpt": "...",
      "score": 0.0
    }
  ]
}

Start by creating the full file tree, then implement file by file.
After implementation, provide exact commands to run the project locally.
```
