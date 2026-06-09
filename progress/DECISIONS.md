# Architectural Decisions

## D-001 — Text in Qdrant payload

**Decision:** Store chunk `text` in the Qdrant point payload alongside `{document_id, chunk_id, chunk_index}`.

**Reason:** The search response must return chunk text. Storing it in the payload avoids an extra SQLite round-trip for every search result (N+1 query problem). The text is already in SQLite chunks table; the Qdrant payload is a denormalized read-optimised copy.

**Impact:** Qdrant index is slightly larger. Acceptable for Stage 1 scale (≤10k documents).

**Reversible:** Yes. If storage becomes a concern, payload can be trimmed and text fetched from SQLite.

---

## D-002 — Synchronous ingestion pipeline

**Decision:** The `POST /api/v1/documents/upload` endpoint runs the full ingestion pipeline synchronously before returning a response.

**Reason:** Stage 1 targets small batches (hundreds of documents). Synchronous ingestion is simpler and easier to debug. Background worker (Celery/ARQ) is planned for Stage 6.

**Impact:** Upload requests may take 5–30 seconds for large PDFs. Acceptable for local dev use.

**Reversible:** Yes. The pipeline is already a function call that can be moved to a background task.

---

## D-003 — Simplified Document model

**Decision:** Document table contains only: `id`, `title`, `file_path`, `file_type`, `ingestion_status`, `created_at`.

**Reason:** Legal metadata extraction (court, case number, ECLI, decision date) is a Stage 2 concern. Adding empty columns now creates noise and false expectations. Schema can be extended via Alembic migration when metadata extraction is added.

**Impact:** No filtering by court or legal domain in Stage 1 search.

**Reversible:** Yes. Alembic ALTER TABLE when Stage 2 metadata is added.

---

## D-004 — No hash-based deduplication in Stage 1

**Decision:** File hash deduplication is deferred to Stage 2 (P1 backlog item).

**Reason:** The Document model spec for Stage 1 does not include `file_hash`. Keeping the model minimal avoids premature complexity.

**Impact:** Same file can be uploaded multiple times in Stage 1. Acceptable for local dev.

**Reversible:** Add `file_hash` column in Stage 2 migration.

---

## D-005 — Qdrant local mode only

**Decision:** Stage 1 uses Qdrant in local file-based mode (`QdrantClient(path=...)`) exclusively.

**Reason:** No Docker required. Data persists at `../data/qdrant/`. Easy to inspect and reset.

**Impact:** Cannot be shared across multiple processes. Fine for single-user local dev.

**Reversible:** Switch to `QDRANT_MODE=server` with Qdrant Docker for Stage 3 scale.

---

## D-006 — Monorepo layout with shared data/

**Decision:** All runtime data (SQLite DB, raw uploads, Qdrant index) lives at `LAWAI/data/`, not inside `backend/`.

**Reason:** Monorepo structure: `backend/`, `frontend/`, `infrastructure/`, and `data/` are siblings. This keeps the backend directory clean and data accessible to future services.

**Impact:** Backend must be run from `backend/` directory so that `../data/` paths resolve correctly.
