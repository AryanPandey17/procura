from fastapi import APIRouter, Depends

from app.dependencies import rag_service
from app.schemas.retrieval import RetrievalQuery, RetrievalResult
from app.services.rag_service import RAGService

router = APIRouter(prefix="/projects/{project_id}/retrieval", tags=["retrieval"])


@router.post("/query", response_model=RetrievalResult)
async def query_retrieval(
    project_id: str,
    request: RetrievalQuery,
    service: RAGService = Depends(rag_service),
) -> RetrievalResult:
    normalized = request.model_copy(update={"project_id": project_id})
    return await service.query(normalized)
