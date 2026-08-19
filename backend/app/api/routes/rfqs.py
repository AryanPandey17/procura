from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import rfq_service
from app.schemas.rfqs import RFQCreateRequest, RFQDraft
from app.services.rfq_service import RFQService

router = APIRouter(tags=["rfqs"])


@router.post("/projects/{project_id}/rfqs", response_model=RFQDraft)
async def create_rfq(
    project_id: str,
    request: RFQCreateRequest,
    service: RFQService = Depends(rfq_service),
) -> RFQDraft:
    normalized = request.model_copy(update={"project_id": project_id})
    return await service.create(normalized)


@router.get("/rfqs/{rfq_id}", response_model=RFQDraft)
async def get_rfq(rfq_id: str, service: RFQService = Depends(rfq_service)) -> RFQDraft:
    rfq = await service.get(rfq_id)
    if not rfq:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="RFQ not found")
    return rfq
