import logging

logger = logging.getLogger(__name__)

EMBEDDING_DIM = 1024  # BAAI/bge-m3 dense dimension


class EmbeddingService:
    def __init__(self, model_name: str, device: str = "cpu") -> None:
        self.model_name = model_name
        self.device = device
        self._model = None

    def _load(self):
        if self._model is None:
            logger.info("Loading embedding model %s on device=%s", self.model_name, self.device)
            from sentence_transformers import SentenceTransformer

            self._model = SentenceTransformer(self.model_name, device=self.device)
            logger.info("Embedding model ready")
        return self._model

    def embed(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        model = self._load()
        vectors = model.encode(
            texts,
            normalize_embeddings=True,
            show_progress_bar=False,
            batch_size=32,
        )
        return vectors.tolist()

    def embed_query(self, query: str) -> list[float]:
        return self.embed([query])[0]


_service: EmbeddingService | None = None


def get_embedding_service() -> EmbeddingService:
    global _service
    if _service is None:
        from app.config import settings

        _service = EmbeddingService(
            model_name=settings.embedding_model,
            device=settings.embedding_device,
        )
    return _service
