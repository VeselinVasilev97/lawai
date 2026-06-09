# Next Task

## Rebuild Stage 1 — file watcher ingestion

The current code uses SQLite + API upload. Replace it with the correct architecture.

### What to build

1. **Remove** SQLite, SQLAlchemy, Alembic, document/chunk models, upload API
2. **Add** `watchdog` file watcher monitoring `data/knowledge_base/`
3. **Keep** PyMuPDF extraction, text cleaner, chunker, embeddings, Qdrant
4. **Store** each chunk in Qdrant with payload: `{ source_file, chunk_index, text, page }`
5. **Keep** semantic search endpoint `POST /api/v1/search`
6. **Keep** health endpoint `GET /health`

### Validation

1. Drop a PDF into `data/knowledge_base/`
2. Watch logs — file watcher detects it, pipeline runs
3. Call `POST /api/v1/search` with a relevant query
4. Verify chunks from that PDF appear in results

### Stage 2 — Metadata extraction (after watcher works)

- Extract from PDF text: court, decision_number, case_number, decision_date, ECLI
- Add extracted fields to Qdrant chunk payload
- Enables filtering search by court, date, etc.
