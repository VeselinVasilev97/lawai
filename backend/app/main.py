from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI

from app.config import settings
from app.logging_config import setup_logging

setup_logging(settings.log_level)

import logging  # noqa: E402 — must follow setup_logging

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting %s (env=%s)", settings.app_name, settings.app_env)

    Path(settings.qdrant_path).mkdir(parents=True, exist_ok=True)

    from app.rag.vector_store import get_vector_store
    get_vector_store().ensure_collection()
    logger.info("Qdrant collection ready")

    from app.watcher import start_watcher, stop_watcher
    start_watcher()

    logger.info("Startup complete — drop PDFs into data/knowledge_base/ to ingest")
    yield

    stop_watcher()
    logger.info("Shutdown complete")


app = FastAPI(
    title=settings.app_name,
    version="0.2.0",
    description="Bulgarian Legal AI — Stage 1: Knowledge Base Ingestion & Semantic Search",
    lifespan=lifespan,
)

from app.api import health, search  # noqa: E402

app.include_router(health.router, tags=["health"])
app.include_router(search.router, prefix="/api/v1/search", tags=["search"])
