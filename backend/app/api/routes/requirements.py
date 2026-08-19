from fastapi import APIRouter, Depends

from app.dependencies import requirement_service
from app.schemas.requirements import ClarificationDecision, RequirementSet
from app.services.requirement_service import RequirementService

router = APIRouter(prefix="/projects/{project_id}/requirements", tags=["requirements"])


@router.post("/extract", response_model=RequirementSet)
async def extract_requirements(
    project_id: str,
    content: str,
    service: RequirementService = Depends(requirement_service),
) -> RequirementSet:
    return await service.extract(project_id, content)


@router.get("/{requirement_id}/clarification", response_model=ClarificationDecision)
async def requirement_clarification(
    project_id: str,
    requirement_id: str,
    service: RequirementService = Depends(requirement_service),
) -> ClarificationDecision:
    requirement = service.repository.requirements[requirement_id]
    return await service.clarify(requirement)
