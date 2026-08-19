from typing import Literal

from pydantic import BaseModel

from app.schemas.common import EvidenceClaim


class RFQLineItem(BaseModel):
    name: str
    quantity: int
    specifications: list[EvidenceClaim]
    certifications_required: list[EvidenceClaim]


class RFQDraft(BaseModel):
    rfq_id: str
    project_id: str
    requirement_id: str
    title: str
    line_items: list[RFQLineItem]
    destination: str | None = None
    deadline: str | None = None
    supplier_ids: list[str]
    status: Literal["draft", "pending_approval", "approved", "revision_requested"] = "draft"


class RFQCreateRequest(BaseModel):
    project_id: str
    requirement_id: str
    supplier_ids: list[str]
    comparison_id: str | None = None
    idempotency_key: str
