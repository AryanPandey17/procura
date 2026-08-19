from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.rfqs import RFQCreateRequest, RFQDraft, RFQLineItem


class RFQService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def create(self, request: RFQCreateRequest) -> RFQDraft:
        requirement = self.repository.requirements[request.requirement_id]
        title = f"RFQ for {requirement.category.text if requirement.category else 'sourcing request'}"
        line_item = RFQLineItem(
            name=requirement.category.text if requirement.category else "Procurement item",
            quantity=int(requirement.quantity.text) if requirement.quantity else 0,
            specifications=requirement.customization + requirement.materials,
            certifications_required=requirement.certifications,
        )
        rfq = RFQDraft(
            rfq_id=new_id("rfq"),
            project_id=request.project_id,
            requirement_id=request.requirement_id,
            title=title,
            line_items=[line_item],
            destination=requirement.destination.text if requirement.destination else None,
            deadline=requirement.deadline.text if requirement.deadline else None,
            supplier_ids=request.supplier_ids,
            status="pending_approval",
        )
        self.repository.rfqs[rfq.rfq_id] = rfq
        return rfq

    async def get(self, rfq_id: str) -> RFQDraft | None:
        return self.repository.rfqs.get(rfq_id)
