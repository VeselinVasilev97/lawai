# 12 Implementation Backlog

## P0 — Must have for first working MVP

- [ ] FastAPI app bootstrapping
- [ ] Settings via `.env`
- [ ] SQLite database
- [ ] SQLAlchemy models
- [ ] Alembic setup
- [ ] Document upload endpoint
- [ ] PDF text extraction
- [ ] TXT text extraction
- [ ] Text cleaner
- [ ] Chunker
- [ ] Basic metadata extractor
- [ ] BGE-M3 embeddings service
- [ ] Qdrant local vector store
- [ ] Semantic search endpoint
- [ ] Ollama client
- [ ] Chat endpoint
- [ ] Source citations
- [ ] README setup guide

## P1 — Reliability

- [ ] Citation verifier
- [ ] Low-confidence refusal
- [ ] Query logs
- [ ] Ingestion logs
- [ ] Duplicate detection by file hash
- [ ] Better metadata confidence scoring
- [ ] Unit tests
- [ ] Golden Q&A evaluation file

## P2 — Scale preparation

- [ ] PostgreSQL support
- [ ] Docker Compose for Qdrant + PostgreSQL
- [ ] Background ingestion worker
- [ ] Batch embeddings
- [ ] Retry failed documents
- [ ] Admin endpoint for ingestion status

## P3 — Legal intelligence

- [ ] Court hierarchy ranking
- [ ] Cited law extractor
- [ ] Cited case extractor
- [ ] Legal domain classifier
- [ ] Case outcome extractor
- [ ] Contradictory practice detector
- [ ] Law versioning design
- [ ] Knowledge graph prototype

## P4 — Productization

- [ ] Authentication
- [ ] User document workspaces
- [ ] Billing/subscriptions
- [ ] Frontend
- [ ] Audit logs
- [ ] GDPR workflows
- [ ] SaaS deployment
