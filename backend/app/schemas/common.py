from datetime import UTC, datetime
from enum import StrEnum
from typing import Any, Literal

from pydantic import BaseModel, Field, model_validator


def utc_now() -> datetime:
    return datetime.now(UTC)


class EvidenceLabel(StrEnum):
    RETRIEVED_FACT = "retrieved_fact"
    AGENT_INFERENCE = "agent_inference"
    MISSING_EVIDENCE = "missing_evidence"
    CONFLICT = "conflict"


class AgentName(StrEnum):
    ORCHESTRATOR = "@Orchestrator"
    REQUIREMENT_ANALYST = "@RequirementAnalyst"
    MARKET_RESEARCHER = "@MarketResearcher"
    PRODUCT_STRATEGIST = "@ProductStrategist"
    RAG_RETRIEVER = "@RAGRetriever"
    SUPPLIER_SCOUT = "@SupplierScout"
    VERIFIER = "@Verifier"
    COMPARISON_ANALYST = "@ComparisonAnalyst"
    RFQ_SPECIALIST = "@RFQSpecialist"
    NEGOTIATOR = "@Negotiator"
    COMMUNICATIONS_AGENT = "@CommunicationsAgent"
    REVIEWER_GUARDRAIL = "@ReviewerGuardrail"


class AgentStatus(StrEnum):
    IDLE = "idle"
    THINKING = "thinking"
    CALLING_TOOL = "calling_tool"
    WAITING_FOR_APPROVAL = "waiting_for_approval"
    DONE = "done"
    ERROR = "error"


class GraphNodeName(StrEnum):
    INGEST_INPUT = "ingest_input"
    UNDERSTAND_REQUIREMENTS = "understand_requirements"
    CLARIFY_IF_REQUIRED = "clarify_if_required"
    CREATE_RESEARCH_PLAN = "create_research_plan"
    MARKET_RESEARCH = "market_research"
    RAG_RETRIEVAL = "rag_retrieval"
    PRODUCT_ANALYSIS = "product_analysis"
    SUPPLIER_SEARCH = "supplier_search"
    VERIFY_AND_SCORE_EVIDENCE = "verify_and_score_evidence"
    COMPARE_PRODUCTS_AND_SUPPLIERS = "compare_products_and_suppliers"
    GENERATE_RECOMMENDATION_REPORT = "generate_recommendation_report"
    GENERATE_BUSINESS_REPORT = "generate_business_report"
    CREATE_RFQ = "create_rfq"
    HUMAN_APPROVAL = "human_approval"
    DRAFT_OR_SEND_SUPPLIER_MESSAGE = "draft_or_send_supplier_message"
    PERSIST_MEMORY_AND_RUN_TRACE = "persist_memory_and_run_trace"


class Citation(BaseModel):
    citation_id: str
    doc_id: str
    chunk_id: str
    source_label: str
    source_uri: str | None = None
    page: int | None = None
    offset_start: int | None = None
    offset_end: int | None = None
    excerpt: str
    retrieved_at: datetime = Field(default_factory=utc_now)


class EvidenceClaim(BaseModel):
    claim_id: str
    text: str
    label: EvidenceLabel
    citations: list[Citation] = Field(default_factory=list)
    confidence: float = Field(ge=0.0, le=1.0)
    missing_evidence_reason: str | None = None
    conflict_summary: str | None = None

    @model_validator(mode="after")
    def validate_evidence(self) -> "EvidenceClaim":
        if self.label == EvidenceLabel.RETRIEVED_FACT and not self.citations:
            raise ValueError("retrieved_fact claims require at least one citation")
        if self.label == EvidenceLabel.MISSING_EVIDENCE and not self.missing_evidence_reason:
            raise ValueError("missing_evidence claims require a reason")
        return self


class TokenUsage(BaseModel):
    input_tokens: int | None = None
    output_tokens: int | None = None
    total_tokens: int | None = None
    estimated_cost_usd: float | None = None


class ApiError(BaseModel):
    error_id: str
    code: Literal[
        "validation_error",
        "not_found",
        "approval_required",
        "approval_rejected",
        "unsupported_claim",
        "tool_timeout",
        "tool_rate_limited",
        "configuration_missing",
        "permission_denied",
        "internal_error",
    ]
    message: str
    details: dict[str, Any] | None = None
    retryable: bool


class HealthResponse(BaseModel):
    status: Literal["ok", "degraded"]
    app_env: str
    mock_mode_available: bool
    missing_required_config: list[str]
    integrations: dict[str, str]
