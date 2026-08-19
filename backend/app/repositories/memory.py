import hashlib
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

from app.schemas.approvals import ApprovalRequest
from app.schemas.artifacts import IngestedArtifact
from app.schemas.auth import Profile
from app.schemas.common import Citation, EvidenceClaim, EvidenceLabel
from app.schemas.comparisons import ComparisonResult
from app.schemas.messages import MessageDraft
from app.schemas.projects import Project
from app.schemas.requirements import RequirementSet
from app.schemas.research import ResearchFinding
from app.schemas.retrieval import RetrievedChunk
from app.schemas.rfqs import RFQDraft
from app.schemas.runs import AgentRun, AgentRunTrace, RunEvent, ToolCallRecord
from app.schemas.suppliers import PriceBand, SupplierCandidate, SupplierRiskScore


def new_id(prefix: str) -> str:
    return f"{prefix}_{uuid4().hex[:12]}"


def stable_hash(payload: Any) -> str:
    encoded = repr(payload).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def make_citation(chunk: RetrievedChunk) -> Citation:
    return Citation(
        citation_id=new_id("cit"),
        doc_id=chunk.doc_id,
        chunk_id=chunk.chunk_id,
        source_label=str(chunk.metadata.get("source_label", "Mock corpus")),
        source_uri=chunk.metadata.get("source_uri"),
        page=chunk.page,
        offset_start=chunk.offset_start,
        offset_end=chunk.offset_end,
        excerpt=chunk.text[:300],
    )


@dataclass
class InMemoryRepository:
    profiles: dict[str, Profile] = field(default_factory=dict)
    projects: dict[str, Project] = field(default_factory=dict)
    artifacts: dict[str, IngestedArtifact] = field(default_factory=dict)
    chunks: dict[str, RetrievedChunk] = field(default_factory=dict)
    requirements: dict[str, RequirementSet] = field(default_factory=dict)
    suppliers: dict[str, SupplierCandidate] = field(default_factory=dict)
    supplier_scores: dict[str, SupplierRiskScore] = field(default_factory=dict)
    research_findings: dict[str, ResearchFinding] = field(default_factory=dict)
    comparisons: dict[str, ComparisonResult] = field(default_factory=dict)
    rfqs: dict[str, RFQDraft] = field(default_factory=dict)
    approvals: dict[str, ApprovalRequest] = field(default_factory=dict)
    messages: dict[str, MessageDraft] = field(default_factory=dict)
    runs: dict[str, AgentRun] = field(default_factory=dict)
    traces: dict[str, AgentRunTrace] = field(default_factory=dict)
    graph_states: dict[str, dict[str, Any]] = field(default_factory=dict)
    run_events: dict[str, list[RunEvent]] = field(default_factory=lambda: defaultdict(list))
    tool_calls: dict[str, list[ToolCallRecord]] = field(default_factory=lambda: defaultdict(list))
    audit_logs: list[dict[str, Any]] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.profiles:
            self.seed()

    def seed(self) -> None:
        profile = Profile(
            profile_id="profile_demo",
            tenant_id="tenant_demo",
            email="buyer@example.test",
            role="owner",
        )
        project = Project(
            project_id="proj_demo",
            tenant_id=profile.tenant_id,
            name="Demo business project",
            description="Seeded mock business workspace with strategy and procurement modules",
            created_by=profile.profile_id,
        )
        self.profiles[profile.profile_id] = profile
        self.projects[project.project_id] = project

        chunk_1 = RetrievedChunk(
            doc_id="doc_bottle_catalog",
            chunk_id="chunk_bottle_001",
            project_id=project.project_id,
            text=(
                "Supplier AtlasDrink offers insulated stainless steel bottles with custom logo "
                "printing, MOQ 1000 units, FOB price range USD 3.10 to 4.20, and lead time 24 days."
            ),
            metadata={
                "source_label": "Mock supplier catalogue",
                "doc_type": "catalogue",
                "category": "insulated bottles",
                "supplier_country": "China",
                "source_uri": "mock://catalogue/atlasdrink",
            },
            page=1,
            offset_start=0,
            offset_end=180,
            similarity_score=0.95,
        )
        chunk_2 = RetrievedChunk(
            doc_id="doc_bottle_cert",
            chunk_id="chunk_bottle_002",
            project_id=project.project_id,
            text=(
                "AtlasDrink supplied an LFGB material declaration dated 2026-02-12. "
                "No FDA certificate was present in the uploaded mock evidence packet."
            ),
            metadata={
                "source_label": "Mock certificate packet",
                "doc_type": "certificate",
                "certification": "LFGB",
                "source_uri": "mock://certificates/atlasdrink",
            },
            page=2,
            offset_start=0,
            offset_end=142,
            similarity_score=0.91,
        )
        chunk_3 = RetrievedChunk(
            doc_id="doc_bottle_review",
            chunk_id="chunk_bottle_003",
            project_id=project.project_id,
            text=(
                "Gym merch buyers in the seeded corpus mention leak resistance, durable powder "
                "coating, and fast logo proofing as recurring purchase criteria."
            ),
            metadata={
                "source_label": "Mock buyer review summary",
                "doc_type": "review",
                "category": "gym merchandise",
                "source_uri": "mock://reviews/gym-bottles",
            },
            page=1,
            offset_start=0,
            offset_end=140,
            similarity_score=0.88,
        )
        for chunk in (chunk_1, chunk_2, chunk_3):
            self.chunks[chunk.chunk_id] = chunk

        atlas_citations = [make_citation(chunk_1), make_citation(chunk_2)]
        supplier = SupplierCandidate(
            supplier_id="supplier_atlasdrink",
            name="AtlasDrink Manufacturing",
            country="China",
            rating=4.6,
            min_moq=1000,
            price_band=PriceBand(min=3.10, max=4.20, currency="USD"),
            lead_time_days=24,
            certifications=[
                EvidenceClaim(
                    claim_id="claim_lfgb",
                    text="AtlasDrink has an LFGB material declaration in the mock evidence packet.",
                    label=EvidenceLabel.RETRIEVED_FACT,
                    citations=[atlas_citations[1]],
                    confidence=0.86,
                ),
                EvidenceClaim(
                    claim_id="claim_fda_missing",
                    text="FDA certification is not present in the mock evidence packet.",
                    label=EvidenceLabel.MISSING_EVIDENCE,
                    citations=[],
                    confidence=0.8,
                    missing_evidence_reason="The certificate packet mentions no FDA certificate.",
                ),
            ],
            capabilities=[
                EvidenceClaim(
                    claim_id="claim_custom_logo",
                    text="AtlasDrink offers custom logo printing for insulated stainless steel bottles.",
                    label=EvidenceLabel.RETRIEVED_FACT,
                    citations=[atlas_citations[0]],
                    confidence=0.9,
                )
            ],
            citations=atlas_citations,
        )
        self.suppliers[supplier.supplier_id] = supplier

    def add_event(self, event: RunEvent) -> None:
        self.run_events[event.run_id].append(event)
        trace = self.traces.get(event.run_id)
        if trace:
            trace.events.append(event)

    def add_tool_call(self, tool_call: ToolCallRecord) -> None:
        self.tool_calls[tool_call.run_id].append(tool_call)
        trace = self.traces.get(tool_call.run_id)
        if trace:
            trace.tool_calls.append(tool_call)


repository = InMemoryRepository()
