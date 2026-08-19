from fastapi import APIRouter, Depends

from app.dependencies import message_service
from app.schemas.messages import MessageDraft, MessageDraftRequest, MessageSendResult, SendMessageRequest
from app.services.message_service import MessageService

router = APIRouter(prefix="/messages", tags=["messages"])


@router.post("/drafts", response_model=MessageDraft)
async def draft_message(
    request: MessageDraftRequest,
    service: MessageService = Depends(message_service),
) -> MessageDraft:
    return await service.draft(request)


@router.get("/drafts", response_model=list[MessageDraft])
async def list_message_drafts(
    project_id: str | None = None,
    service: MessageService = Depends(message_service),
) -> list[MessageDraft]:
    return await service.list_for_project(project_id)


@router.post("/{message_id}/send", response_model=MessageSendResult)
async def send_message(
    message_id: str,
    request: SendMessageRequest,
    service: MessageService = Depends(message_service),
) -> MessageSendResult:
    normalized = request.model_copy(update={"message_id": message_id})
    return await service.send(normalized)
