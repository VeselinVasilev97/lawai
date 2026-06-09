import logging

from app.rag.embeddings import get_embedding_service
from app.rag.vector_store import get_vector_store
from app.schemas import SearchResponse, SearchResult

logger = logging.getLogger(__name__)


class SearchService:
    def search(self, query: str, top_k: int = 10) -> SearchResponse:
        query_vector = get_embedding_service().embed_query(query)
        hits = get_vector_store().search(query_vector, top_k=top_k)

        results = []
        for hit in hits:
            payload = hit.payload or {}
            results.append(
                SearchResult(
                    source_file=payload.get("source_file", ""),
                    chunk_index=payload.get("chunk_index", 0),
                    score=round(float(hit.score), 4),
                    text=payload.get("text", ""),
                )
            )

        logger.debug(
            "Search returned %d results  top_score=%.4f  query=%r",
            len(results),
            results[0].score if results else 0.0,
            query[:60],
        )
        return SearchResponse(results=results)
