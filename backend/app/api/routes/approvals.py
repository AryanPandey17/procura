from fastapi import APIRouter, Depends

from app.dependencies import approval_service
from app.schemas.approvals import ApprovalDecision, ApprovalRequest, ApprovalRequestCreate
from app.services.approval_service import ApprovalService

router = APIRouter(prefix="/approvals", tags=["approvals"])


@router.post("", response_model=ApprovalRequest)
async def create_approval(
    request: ApprovalRequestCreate,
    service: ApprovalService = Depends(approval_service),
) -> ApprovalRequest:
    return await service.create(request)


@router.get("", response_model=list[ApprovalRequest])
async def list_approvals(
    run_id: str | None = None,
    service: ApprovalService = Depends(approval_service),
) -> list[ApprovalRequest]:
    return await service.list_for_run(run_id)


@router.post("/{approval_id}/decision", response_model=ApprovalRequest)
async def decide_approval(
    approval_id: str,
    request: ApprovalDecision,
    service: ApprovalService = Depends(approval_service),
) -> ApprovalRequest:
    normalized = request.model_copy(update={"approval_id": approval_id})
    return await service.decide(normalized)
