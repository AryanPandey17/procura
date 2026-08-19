from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.common import Citation, utc_now


class MessageDraftRequest(BaseModel):
    project_id: str
    supplier_id: str
    rfq_id: str | None = None
    negotiation_round_id: str | None = None
    purpose: Literal["inquiry", "rfq", "follow_up", "counteroffer"]
    idempotency_key: str


class MessageDraft(BaseModel):
    message_id: str
    project_id: str
    supplier_id: str
    rfq_id: str | None = None
    subject: str
    body: str
    citations: list[Citation] = Field(default_factory=list)
    status: Literal["draft", "pending_approval", "approved_to_send", "sent_mock", "sent"] = "draft"


class SendMessageRequest(BaseModel):
    message_id: str
    approval_id: str
    idempotency_key: str


class MessageSendResult(BaseModel):
    message_id: str
    status: Literal["sent_mock", "sent"]
    sent_at: datetime = Field(default_factory=utc_now)
    provider_message_id: str | None = None
