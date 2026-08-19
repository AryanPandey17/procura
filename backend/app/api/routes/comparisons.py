from fastapi import APIRouter, Depends

from app.dependencies import comparison_service
from app.schemas.comparisons import ComparisonRequest, ComparisonResult
from app.services.comparison_service import ComparisonService

router = APIRouter(prefix="/projects/{project_id}/comparisons", tags=["comparisons"])


@router.post("", response_model=ComparisonResult)
async def create_comparison(
    project_id: str,
    request: ComparisonRequest,
    service: ComparisonService = Depends(comparison_service),
) -> ComparisonResult:
    normalized = request.model_copy(update={"project_id": project_id})
    return await service.compare(normalized)
