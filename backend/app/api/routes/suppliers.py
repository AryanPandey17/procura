from fastapi import APIRouter, Depends

from app.dependencies import supplier_service
from app.schemas.suppliers import SupplierListResponse, SupplierRiskScore, SupplierSearchFilters, VerificationResult
from app.services.supplier_service import SupplierService

router = APIRouter(prefix="/projects/{project_id}/suppliers", tags=["suppliers"])


@router.get("", response_model=SupplierListResponse)
async def list_suppliers(
    project_id: str,
    max_moq: int | None = None,
    min_rating: float | None = None,
    service: SupplierService = Depends(supplier_service),
) -> SupplierListResponse:
    return await service.search(SupplierSearchFilters(max_moq=max_moq, min_rating=min_rating))


@router.post("/search", response_model=SupplierListResponse)
async def search_suppliers(
    project_id: str,
    filters: SupplierSearchFilters,
    service: SupplierService = Depends(supplier_service),
) -> SupplierListResponse:
    return await service.search(filters)


@router.post("/verify", response_model=tuple[VerificationResult, list[SupplierRiskScore]])
async def verify_suppliers(
    project_id: str,
    supplier_ids: list[str],
    service: SupplierService = Depends(supplier_service),
) -> tuple[VerificationResult, list[SupplierRiskScore]]:
    suppliers = [service.repository.suppliers[supplier_id] for supplier_id in supplier_ids]
    return await service.verify_and_score(suppliers)
