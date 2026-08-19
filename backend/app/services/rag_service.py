import math
import re

from app.repositories.memory import InMemoryRepository, make_citation
from app.schemas.retrieval import RetrievalQuery, RetrievalResult, RetrievedChunk


class RAGService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def query(self, request: RetrievalQuery) -> RetrievalResult:
        query_terms = self._terms(request.query)
        scored: list[RetrievedChunk] = []
        for chunk in self.repository.chunks.values():
            if chunk.project_id != request.project_id:
                continue
            if not self._matches_filters(chunk, request):
                continue
            chunk_terms = self._terms(chunk.text)
            overlap = len(query_terms & chunk_terms)
            full_text = overlap / max(len(query_terms), 1)
            vectorish = overlap / math.sqrt(max(len(query_terms), 1) * max(len(chunk_terms), 1))
            score = (0.55 * vectorish) + (0.45 * full_text)
            if score > 0 or not query_terms:
                scored.append(
                    chunk.model_copy(
                        update={
                            "similarity_score": round(vectorish, 4),
                            "full_text_score": round(full_text, 4),
                            "rerank_score": round(score, 4) if request.rerank else None,
                        }
                    )
                )
        scored.sort(key=lambda item: item.rerank_score or item.similarity_score or 0, reverse=True)
        chunks = scored[: request.top_k]
        return RetrievalResult(
            query=request,
            chunks=chunks,
            citations=[make_citation(chunk) for chunk in chunks],
        )

    def _terms(self, text: str) -> set[str]:
        return {term for term in re.findall(r"[a-zA-Z0-9]+", text.lower()) if len(term) > 2}

    def _matches_filters(self, chunk: RetrievedChunk, request: RetrievalQuery) -> bool:
        filters = request.filters
        metadata = chunk.metadata
        if filters.doc_type and metadata.get("doc_type") not in filters.doc_type:
            return False
        if filters.supplier_country and metadata.get("supplier_country") not in filters.supplier_country:
            return False
        if filters.category and metadata.get("category") not in filters.category:
            return False
        if filters.certification and metadata.get("certification") not in filters.certification:
            return False
        return True
