from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Bulgarian Legal AI"
    app_env: str = "development"
    log_level: str = "INFO"

    # Knowledge base — folder watched for incoming PDFs/TXTs
    knowledge_base_dir: str = "../data/knowledge_base"

    # Qdrant
    qdrant_mode: str = "local"  # "local" | "server"
    qdrant_path: str = "../data/qdrant"
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "legal_chunks"

    # Embeddings — BAAI/bge-m3 (multilingual, 1024-dim dense vectors)
    embedding_model: str = "BAAI/bge-m3"
    embedding_device: str = "cpu"  # "cpu" | "cuda"

    # Chunking
    chunk_size: int = 1000
    chunk_overlap: int = 200

    # Search
    retrieval_top_k: int = 10


settings = Settings()
