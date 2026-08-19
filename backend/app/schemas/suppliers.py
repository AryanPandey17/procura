from pydantic import BaseModel, Field

from app.schemas.common import Citation, EvidenceClaim


class PriceBand(BaseModel):
    min: float | None = None
    max: float | None = None
    currency: str = "USD"


class SupplierSearchFilters(BaseModel):
    countries: list[str] | None = None
    max_moq: int | None = None
    price_band: PriceBand | None = None
    min_rating: float | None = None
    certifications: list[str] | None = None
    supports_oem: bool | None = None
    supports_odm: bool | None = None
    customization_required: bool | None = None
    max_lead_time_days: int | None = None


class SupplierCandidate(BaseModel):
    supplier_id: str
    name: str
    country: str | None = None
    rating: float | None = None
    min_moq: int | None = None
    price_band: PriceBand | None = None
    lead_time_days: int | None = None
    certifications: list[EvidenceClaim] = Field(default_factory=list)
    capabilities: list[EvidenceClaim] = Field(default_factory=list)
    citations: list[Citation] = Field(default_factory=list)


class SupplierListResponse(BaseModel):
    suppliers: list[SupplierCandidate]


class VerificationResult(BaseModel):
    result_id: str
    claims_checked: list[EvidenceClaim]
    unsupported_claims: list[EvidenceClaim]
    conflicts: list[EvidenceClaim]
    groundedness_score: float = Field(ge=0.0, le=1.0)
    summary: str


class SupplierRiskScore(BaseModel):
    supplier_id: str
    trust_score: float = Field(ge=0.0, le=1.0)
    capability_score: float = Field(ge=0.0, le=1.0)
    risk_score: float = Field(ge=0.0, le=1.0)
    evidence_quality: float = Field(ge=0.0, le=1.0)
    formula_version: str = "supplier_score_v1"
    component_scores: dict[str, float]
    rationale: list[EvidenceClaim]
