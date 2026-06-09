import logging

from fastapi import APIRouter

from app.schemas import HealthResponse
from app.watcher import watcher_status

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/health", response_model=HealthResponse, summary="System health check")
def health_check() -> HealthResponse:
    qdrant_status = "ok"
    try:
        from app.rag.vector_store import get_vector_store
        info = get_vector_store().collection_info()
        if info.get("status") != "ok":
            qdrant_status = info.get("status", "error")
    except Exception as exc:
        qdrant_status = f"error: {exc}"

    embeddings_status = "ok"
    try:
        from app.rag.embeddings import get_embedding_service
        svc = get_embedding_service()
        embeddings_status = "loaded" if svc._model is not None else "available (not yet loaded)"
    except Exception as exc:
        embeddings_status = f"error: {exc}"

    ws = watcher_status()

    overall = (
        "ok"
        if all(
            s in ("ok", "loaded", "available (not yet loaded)", "running")
            for s in (qdrant_status, embeddings_status, ws)
        )
        else "degraded"
    )

    return HealthResponse(
        status=overall,
        version="0.2.0",
        qdrant=qdrant_status,
        embeddings=embeddings_status,
        watcher=ws,
    )
