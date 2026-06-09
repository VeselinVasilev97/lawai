from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=2000)
    top_k: int = Field(default=10, ge=1, le=50)


class SearchResult(BaseModel):
    source_file: str
    chunk_index: int
    score: float
    text: str


class SearchResponse(BaseModel):
    results: list[SearchResult]


class HealthResponse(BaseModel):
    status: str
    version: str
    qdrant: str
    embeddings: str
    watcher: str
