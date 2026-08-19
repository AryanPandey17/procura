from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.messages import MessageDraft, MessageDraftRequest, MessageSendResult, SendMessageRequest
from app.services.approval_service import ApprovalService


class MessageService:
    def __init__(self, repository: InMemoryRepository, approval_service: ApprovalService) -> None:
        self.repository = repository
        self.approval_service = approval_service

    async def draft(self, request: MessageDraftRequest) -> MessageDraft:
        supplier = self.repository.suppliers[request.supplier_id]
        rfq = self.repository.rfqs.get(request.rfq_id or "")
        subject = f"RFQ inquiry: {rfq.title if rfq else 'Sourcing request'}"
        body = (
            f"Hello {supplier.name},\n\n"
            "We are preparing a non-binding sourcing inquiry based on approved requirements. "
            "Please confirm MOQ, price band, lead time, customization options, and certificate evidence.\n\n"
            "This draft is generated in mock mode and cannot be sent without human approval."
        )
        draft = MessageDraft(
            message_id=new_id("message"),
            project_id=request.project_id,
            supplier_id=request.supplier_id,
            rfq_id=request.rfq_id,
            subject=subject,
            body=body,
            citations=supplier.citations,
            status="pending_approval",
        )
        self.repository.messages[draft.message_id] = draft
        return draft

    async def list_for_project(self, project_id: str | None = None) -> list[MessageDraft]:
        messages = list(self.repository.messages.values())
        if project_id:
            messages = [message for message in messages if message.project_id == project_id]
        return messages

    async def send(self, request: SendMessageRequest) -> MessageSendResult:
        draft = self.repository.messages[request.message_id]
        payload = {"message_id": draft.message_id, "subject": draft.subject, "body": draft.body}
        await self.approval_service.require_approved(request.approval_id, "send_supplier_message", payload)
        sent = draft.model_copy(update={"status": "sent_mock"})
        self.repository.messages[sent.message_id] = sent
        self.repository.audit_logs.append(
            {
                "action": "message.send_mock",
                "target_id": sent.message_id,
                "approval_id": request.approval_id,
                "idempotency_key": request.idempotency_key,
            }
        )
        return MessageSendResult(message_id=sent.message_id, status="sent_mock")
