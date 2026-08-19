from pydantic import BaseModel, Field

from app.schemas.common import EvidenceClaim


class ComparisonWeights(BaseModel):
    price_fit: float = 0.20
    moq_fit: float = 0.15
    lead_time_fit: float = 0.15
    shipping_fit: float = 0.10
    rating_quality: float = 0.10
    certification_support: float = 0.10
    customization_fit: float = 0.10
    evidence_quality: float = 0.10
    risk_penalty: float = 0.15


class ComparisonRubric(BaseModel):
    rubric_id: str
    weights: ComparisonWeights = Field(default_factory=ComparisonWeights)


class RankedSupplier(BaseModel):
    supplier_id: str
    rank: int
    overall_score: float
    component_scores: dict[str, float]
    strengths: list[EvidenceClaim]
    risks: list[EvidenceClaim]


class ComparisonRequest(BaseModel):
    project_id: str
    supplier_ids: list[str]
    rubric: ComparisonRubric
    idempotency_key: str


class ComparisonResult(BaseModel):
    comparison_id: str
    project_id: str
    rubric: ComparisonRubric
    ranked_suppliers: list[RankedSupplier]
