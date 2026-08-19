from fastapi import APIRouter, Depends

from app.dependencies import research_service
from app.schemas.research import OpportunityScore, ProductBrief, ResearchFinding
from app.services.research_service import ResearchService

router = APIRouter(prefix="/projects/{project_id}/research", tags=["research"])


@router.get("/product", response_model=list[ResearchFinding])
async def product_research(
    project_id: str,
    query: str = "insulated bottle sourcing",
    service: ResearchService = Depends(research_service),
) -> list[ResearchFinding]:
    return await service.product_research(project_id, query)


@router.get("/opportunity", response_model=OpportunityScore)
async def opportunity_score(project_id: str, service: ResearchService = Depends(research_service)) -> OpportunityScore:
    return await service.opportunity_score(project_id)


@router.get("/product-brief", response_model=ProductBrief)
async def product_brief(project_id: str, service: ResearchService = Depends(research_service)) -> ProductBrief:
    return await service.product_brief(project_id)
