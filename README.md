# LAWAI — Bulgarian Legal AI

Local-first RAG system for Bulgarian legal documents.

## Monorepo structure

```
LAWAI/
  backend/          # FastAPI backend (Stage 1 — active)
  frontend/         # Planned
  infrastructure/   # Planned
  data/             # Shared runtime data (SQLite, Qdrant, raw uploads)
  docs/             # Architecture and design documentation
```

## Quick start

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"

# Start Ollama and pull the model (one-time, ~5 GB)
ollama pull qwen3:8b

uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs

## Documentation

See [docs/](docs/) for architecture, pipeline design, model strategy, and stage roadmap.
