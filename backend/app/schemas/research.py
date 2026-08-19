from pydantic import BaseModel

from app.schemas.common import EvidenceClaim


class ResearchPlan(BaseModel):
    plan_id: str
    run_id: str
    objectives: list[str]
    queries: list[str]
    required_sources: list[str]
    parallel_tasks: list[str]
    risk_checks: list[str]


class ResearchFinding(BaseModel):
    finding_id: str
    topic: str
    summary: EvidenceClaim
    supporting_claims: list[EvidenceClaim]
    risks: list[EvidenceClaim]
    confidence: float


class OpportunityScore(BaseModel):
    opportunity_id: str
    market_score: float
    margin_potential_score: float
    risk_score: float
    confidence: float
    rationale: list[EvidenceClaim]


class ProductBrief(BaseModel):
    brief_id: str
    title: str
    target_customer: EvidenceClaim
    proposed_features: list[EvidenceClaim]
    pain_points: list[EvidenceClaim]
    differentiation: list[EvidenceClaim]
    missing_evidence: list[EvidenceClaim]


class BusinessReport(BaseModel):
    report_id: str
    project_id: str
    title: str
    executive_summary: list[EvidenceClaim]
    business_model: list[EvidenceClaim]
    target_customer: list[EvidenceClaim]
    validation_steps: list[EvidenceClaim]
    go_to_market_plan: list[EvidenceClaim]
    operations_plan: list[EvidenceClaim]
    risks: list[EvidenceClaim]
    key_metrics: list[EvidenceClaim]
    next_actions: list[EvidenceClaim]
    missing_evidence: list[EvidenceClaim]
    confidence: float


class RecommendationReport(BaseModel):
    report_id: str
    project_id: str
    executive_summary: list[EvidenceClaim]
    recommended_suppliers: list[str]
    comparison_id: str
    rfq_id: str | None = None
    risks: list[EvidenceClaim]
    missing_evidence: list[EvidenceClaim]
