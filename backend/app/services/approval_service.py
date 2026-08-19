from datetime import UTC, datetime
from typing import Any

from fastapi import HTTPException, status

from app.repositories.memory import InMemoryRepository, new_id, stable_hash
from app.schemas.approvals import ApprovalDecision, ApprovalRequest, ApprovalRequestCreate


class ApprovalService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def create(self, request: ApprovalRequestCreate) -> ApprovalRequest:
        approval = ApprovalRequest(
            approval_id=new_id("approval"),
            project_id=request.project_id,
            run_id=request.run_id,
            action_type=request.action_type,
            summary=request.summary,
            payload=request.payload,
            payload_hash=stable_hash(request.payload),
            risk_summary=request.risk_summary,
            status="pending",
        )
        self.repository.approvals[approval.approval_id] = approval
        self.repository.audit_logs.append(
            {
                "action": "approval.create",
                "target_id": approval.approval_id,
                "idempotency_key": request.idempotency_key,
            }
        )
        return approval

    async def list_for_run(self, run_id: str | None = None) -> list[ApprovalRequest]:
        approvals = list(self.repository.approvals.values())
        if run_id:
            approvals = [approval for approval in approvals if approval.run_id == run_id]
        return approvals

    async def decide(self, decision: ApprovalDecision) -> ApprovalRequest:
        approval = self.repository.approvals.get(decision.approval_id)
        if not approval:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Approval not found")
        updated = approval.model_copy(
            update={
                "status": decision.status,
                "decided_at": datetime.now(UTC),
                "decided_by": decision.decided_by,
            }
        )
        self.repository.approvals[updated.approval_id] = updated
        self.repository.audit_logs.append(
            {
                "action": "approval.decision",
                "target_id": updated.approval_id,
                "status": decision.status,
                "actor_id": decision.decided_by,
                "idempotency_key": decision.idempotency_key,
            }
        )
        return updated

    async def require_approved(self, approval_id: str, action_type: str, payload: dict[str, Any]) -> ApprovalRequest:
        approval = self.repository.approvals.get(approval_id)
        if not approval:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Approval required")
        if approval.status != "approved":
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Approval is not approved")
        if approval.action_type != action_type:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Approval action mismatch")
        if approval.payload_hash != stable_hash(payload):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Approval payload mismatch")
        return approval
