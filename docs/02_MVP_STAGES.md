# 02 MVP Stages

## Stage 0 — Project foundation

### Goal
Create a clean, professional backend foundation.

### Deliverables
- FastAPI app
- Configuration system
- Logging
- Health endpoint
- Basic tests
- Local development setup

### Done when
The backend starts and `/health` returns OK.

---

## Stage 1 — Knowledge base ingestion (file watcher)

### Goal
Watch a folder and automatically ingest PDFs into the vector store.

### Deliverables
- `data/knowledge_base/` watched folder
- File watcher (watchdog) — detects new PDFs on drop
- PDF text extraction with PyMuPDF
- Text cleaning
- Chunking (1000 chars, 200 overlap)
- Embeddings (BAAI/bge-m3)
- Qdrant storage — chunk text + metadata in payload
- No SQL database

### Done when
Dropping a PDF into `data/knowledge_base/` automatically results in searchable chunks in Qdrant.

---

## Stage 2 — Metadata extraction

### Goal
Automatically extract basic legal metadata.

### Deliverables
- Regex extraction for:
  - court name
  - decision number
  - decision date
  - case number
  - ECLI
  - cited articles
  - cited laws
- Metadata confidence scores
- Raw metadata JSON storage

### Done when
At least 70% of uploaded documents receive useful metadata.

---

## Stage 3 — Vector search

### Goal
Enable semantic retrieval.

### Deliverables
- Embedding service using BAAI/bge-m3
- Qdrant local mode for development
- Qdrant server mode via Docker Compose
- Vector collection creation
- Chunk vector indexing
- Top-k semantic retrieval
- Metadata filters

### Done when
A natural language query returns relevant chunks.

---

## Stage 4 — RAG answer generation

### Goal
Generate grounded legal answers.

### Deliverables
- Ollama LLM client
- Legal system prompt
- Context builder
- Citation formatting
- Answer endpoint `/chat`
- Refusal behavior when sources are insufficient

### Done when
A question returns a useful answer with cited sources.

---

## Stage 5 — Quality and reliability

### Goal
Reduce hallucinations and improve legal reliability.

### Deliverables
- Reranking layer
- Citation verifier
- Source coverage checker
- Evaluation dataset
- Golden Q&A tests
- Answer quality scoring

### Done when
The system can be tested against fixed legal questions.

---

## Stage 6 — Scale preparation

### Goal
Prepare for millions of documents.

### Deliverables
- Parallel batch embedding (multiple workers)
- Qdrant server mode via Docker
- Ingestion progress tracking (in-memory or Redis)
- Dockerized services
- Backup strategy
- Monitoring

### Done when
The system can ingest millions of PDFs without blocking or crashing.
