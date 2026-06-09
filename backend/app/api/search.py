import logging

from fastapi import APIRouter, HTTPException

from app.schemas import SearchRequest, SearchResponse
from app.services.search_service import SearchService

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/", response_model=SearchResponse, summary="Semantic search over the knowledge base")
def semantic_search(request: SearchRequest) -> SearchResponse:
    try:
        return SearchService().search(request.query, top_k=request.top_k)
    except Exception as exc:
        logger.exception("Search failed")
        raise HTTPException(status_code=500, detail=f"Search error: {exc}")
