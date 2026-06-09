import logging
import uuid

from app.rag.embeddings import EMBEDDING_DIM

logger = logging.getLogger(__name__)


class VectorStore:
    """
    Qdrant wrapper for Stage 1.

    Payload schema per point:
        {
            "document_id": str,
            "chunk_id":    str,
            "chunk_index": int,
            "text":        str   # stored for zero-latency search response
        }
    """

    def __init__(self, mode: str, path: str, url: str, collection: str) -> None:
        self.collection = collection
        self.client = self._make_client(mode, path, url)

    @staticmethod
    def _make_client(mode: str, path: str, url: str):
        from qdrant_client import QdrantClient

        if mode == "local":
            logger.info("Qdrant: local file mode  path=%s", path)
            return QdrantClient(path=path)
        logger.info("Qdrant: server mode  url=%s", url)
        return QdrantClient(url=url)

    def ensure_collection(self) -> None:
        from qdrant_client.models import Distance, VectorParams

        existing = {c.name for c in self.client.get_collections().collections}
        if self.collection not in existing:
            logger.info(
                "Creating Qdrant collection '%s'  dim=%d  distance=COSINE",
                self.collection, EMBEDDING_DIM,
            )
            self.client.create_collection(
                collection_name=self.collection,
                vectors_config=VectorParams(size=EMBEDDING_DIM, distance=Distance.COSINE),
            )
        else:
            logger.debug("Qdrant collection '%s' already exists", self.collection)

    def upsert(self, embeddings: list[list[float]], payloads: list[dict]) -> None:
        """Insert or update vectors with their payloads."""
        from qdrant_client.models import PointStruct

        points = [
            PointStruct(id=str(uuid.uuid4()), vector=vec, payload=payload)
            for vec, payload in zip(embeddings, payloads)
        ]
        self.client.upsert(collection_name=self.collection, points=points)
        logger.debug("Upserted %d points into '%s'", len(points), self.collection)

    def search(self, query_vector: list[float], top_k: int = 10) -> list:
        """Return top_k nearest neighbours."""
        return self.client.search(
            collection_name=self.collection,
            query_vector=query_vector,
            limit=top_k,
            with_payload=True,
        )

    def collection_info(self) -> dict:
        try:
            info = self.client.get_collection(self.collection)
            return {"status": "ok", "vectors_count": info.vectors_count}
        except Exception as exc:
            return {"status": f"error: {exc}"}


_store: VectorStore | None = None


def get_vector_store() -> VectorStore:
    global _store
    if _store is None:
        from app.config import settings

        _store = VectorStore(
            mode=settings.qdrant_mode,
            path=settings.qdrant_path,
            url=settings.qdrant_url,
            collection=settings.qdrant_collection,
        )
    return _store
