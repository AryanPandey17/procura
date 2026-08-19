from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field

from app.schemas.common import EvidenceClaim, utc_now

ActionType = Literal[
    "send_supplier_message",
    "accept_terms",
    "place_order",
    "expose_private_file",
    "financial_or_legal_commitment",
]


class ApprovalRequestCreate(BaseModel):
    project_id: str
    run_id: str | None = None
    action_type: ActionType
    summary: str
    payload: dict[str, Any]
    risk_summary: list[EvidenceClaim] = Field(default_factory=list)
    idempotency_key: str


class ApprovalRequest(BaseModel):
    approval_id: str
    project_id: str
    run_id: str | None = None
    action_type: ActionType
    summary: str
    payload: dict[str, Any]
    payload_hash: str
    risk_summary: list[EvidenceClaim] = Field(default_factory=list)
    status: Literal["pending", "approved", "rejected", "changes_requested"] = "pending"
    created_at: datetime = Field(default_factory=utc_now)
    decided_at: datetime | None = None
    decided_by: str | None = None


class ApprovalDecision(BaseModel):
    approval_id: str
    status: Literal["approved", "rejected", "changes_requested"]
    decided_by: str
    comment: str | None = None
    idempotency_key: str
