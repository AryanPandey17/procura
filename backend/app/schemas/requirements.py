from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.common import EvidenceClaim


class ClarificationQuestion(BaseModel):
    question_id: str
    field_name: str
    question: str
    reason_required: str
    choices: list[str] | None = None


class ClarificationDecision(BaseModel):
    needs_clarification: bool
    questions: list[ClarificationQuestion] = Field(default_factory=list)
    rationale: str


class RequirementSet(BaseModel):
    requirement_id: str
    project_id: str
    workflow_domain: Literal["general_business", "procurement"] = "procurement"
    business_stage: Literal["idea", "validation", "launch", "growth", "operations", "unknown"] = "unknown"
    desired_outcome: EvidenceClaim | None = None
    category: EvidenceClaim | None = None
    audience: EvidenceClaim | None = None
    budget: EvidenceClaim | None = None
    target_moq: EvidenceClaim | None = None
    materials: list[EvidenceClaim] = Field(default_factory=list)
    quantity: EvidenceClaim | None = None
    customization: list[EvidenceClaim] = Field(default_factory=list)
    certifications: list[EvidenceClaim] = Field(default_factory=list)
    destination: EvidenceClaim | None = None
    deadline: EvidenceClaim | None = None
    required_missing_fields: list[str] = Field(default_factory=list)
    optional_missing_fields: list[str] = Field(default_factory=list)
    status: Literal["draft", "needs_clarification", "validated", "approved"] = "draft"


class ClarificationAnswerRequest(BaseModel):
    run_id: str
    answers: list[dict[str, str]]
    idempotency_key: str
