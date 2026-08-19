from typing import Any

from pydantic import BaseModel, Field

from app.schemas.common import Citation


class RetrievalFilters(BaseModel):
    doc_type: list[str] | None = None
    supplier_country: list[str] | None = None
    category: list[str] | None = None
    certification: list[str] | None = None
    min_created_at: str | None = None


class RetrievalQuery(BaseModel):
    query: str
    project_id: str
    filters: RetrievalFilters = Field(default_factory=RetrievalFilters)
    top_k: int = Field(default=5, ge=1, le=20)
    rerank: bool = True


class RetrievedChunk(BaseModel):
    doc_id: str
    chunk_id: str
    project_id: str
    text: str
    metadata: dict[str, Any] = Field(default_factory=dict)
    page: int | None = None
    offset_start: int | None = None
    offset_end: int | None = None
    similarity_score: float | None = None
    full_text_score: float | None = None
    rerank_score: float | None = None


class RetrievalResult(BaseModel):
    query: RetrievalQuery
    chunks: list[RetrievedChunk]
    citations: list[Citation]
