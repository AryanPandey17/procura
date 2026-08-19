import asyncio
from typing import Any, cast

from langgraph.graph import END, StateGraph

from app.graphs.state import ProcurementGraphState
from app.observability.tracing import TraceService
from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.approvals import ApprovalRequestCreate
from app.schemas.common import AgentName, AgentStatus, EvidenceClaim, EvidenceLabel, GraphNodeName
from app.schemas.comparisons import ComparisonRequest, ComparisonRubric
from app.schemas.messages import MessageDraftRequest, SendMessageRequest
from app.schemas.research import RecommendationReport, ResearchPlan
from app.schemas.retrieval import RetrievalQuery
from app.schemas.rfqs import RFQCreateRequest
from app.schemas.runs import StartRunRequest
from app.schemas.suppliers import SupplierSearchFilters
from app.services.approval_service import ApprovalService
from app.services.comparison_service import ComparisonService
from app.services.document_service import DocumentService
from app.services.message_service import MessageService
from app.services.rag_service import RAGService
from app.services.requirement_service import RequirementService
from app.services.research_service import ResearchService
from app.services.rfq_service import RFQService
from app.services.supplier_service import SupplierService


def build_graph() -> Any:
    graph = StateGraph(ProcurementGraphState)
    for node in [
        "ingest_input",
        "understand_requirements",
        "clarify_if_required",
        "create_research_plan",
        "market_research",
        "rag_retrieval",
        "product_analysis",
        "supplier_search",
        "verify_and_score_evidence",
        "compare_products_and_suppliers",
        "generate_recommendation_report",
        "generate_business_report",
        "create_rfq",
        "human_approval",
        "draft_or_send_supplier_message",
        "persist_memory_and_run_trace",
    ]:
        graph.add_node(node, lambda state: state)
    graph.set_entry_point("ingest_input")
    graph.add_edge("ingest_input", "understand_requirements")
    graph.add_edge("understand_requirements", "clarify_if_required")
    graph.add_conditional_edges(
        "clarify_if_required",
        lambda state: (
            "ingest_input" if state.get("clarification", {}).get("needs_clarification") else "create_research_plan"
        ),
    )
    graph.add_edge("create_research_plan", "market_research")
    graph.add_edge("create_research_plan", "rag_retrieval")
    graph.add_edge("create_research_plan", "product_analysis")
    graph.add_edge("create_research_plan", "supplier_search")
    graph.add_edge(
        ["market_research", "rag_retrieval", "product_analysis", "supplier_search"],
        "verify_and_score_evidence",
    )
    graph.add_edge("verify_and_score_evidence", "compare_products_and_suppliers")
    graph.add_edge("compare_products_and_suppliers", "generate_recommendation_report")
    graph.add_edge("generate_recommendation_report", "create_rfq")
    graph.add_edge("create_rfq", "human_approval")
    graph.add_conditional_edges(
        "human_approval",
        lambda state: (
            "draft_or_send_supplier_message"
            if state.get("approval", {}).get("status") == "approved"
            else "persist_memory_and_run_trace"
        ),
    )
    graph.add_edge("draft_or_send_supplier_message", "persist_memory_and_run_trace")
    graph.add_edge("persist_memory_and_run_trace", END)
    return graph.compile()


class WorkflowRunner:
    def __init__(
        self,
        repository: InMemoryRepository,
        document_service: DocumentService,
        requirement_service: RequirementService,
        rag_service: RAGService,
        research_service: ResearchService,
        supplier_service: SupplierService,
        comparison_service: ComparisonService,
        rfq_service: RFQService,
        approval_service: ApprovalService,
        message_service: MessageService,
    ) -> None:
        self.repository = repository
        self.trace = TraceService(repository)
        self.document_service = document_service
        self.requirement_service = requirement_service
        self.rag_service = rag_service
        self.research_service = research_service
        self.supplier_service = supplier_service
        self.comparison_service = comparison_service
        self.rfq_service = rfq_service
        self.approval_service = approval_service
        self.message_service = message_service

    async def run(self, run_id: str, request: StartRunRequest) -> ProcurementGraphState:
        state: ProcurementGraphState = {
            "run_id": run_id,
            "project_id": request.project_id,
            "input_text": request.input.content or "",
            "checkpoints": [],
        }
        await self._emit(run_id, request.project_id, "run_started", None, AgentName.ORCHESTRATOR)
        state = await self.ingest_input(state, request)
        state = await self.understand_requirements(state)
        workflow_domain = state["requirements"].get("workflow_domain", "procurement")
        self.repository.runs[run_id].workflow_name = (
            "primary_business_workflow" if workflow_domain == "general_business" else "primary_sourcing_workflow"
        )
        state = await self.clarify_if_required(state)
        if workflow_domain == "general_business":
            state = await self.create_research_plan(state)
            state = await self.generate_business_report(state)
            self.repository.runs[run_id].status = "completed"
            state = await self.persist_memory_and_run_trace(state)
            self.repository.runs[run_id].current_node = GraphNodeName.PERSIST_MEMORY_AND_RUN_TRACE
            await self._emit(
                run_id,
                request.project_id,
                "run_completed",
                GraphNodeName.PERSIST_MEMORY_AND_RUN_TRACE,
                AgentName.ORCHESTRATOR,
                AgentStatus.DONE,
                "General business workflow completed with an action plan.",
                {"business_report": state.get("business_report")},
            )
            self.repository.graph_states[run_id] = dict(state)
            return state
        if state["clarification"]["needs_clarification"]:
            self.repository.runs[run_id].status = "running"
            self.repository.runs[run_id].current_node = GraphNodeName.CLARIFY_IF_REQUIRED
            self.repository.graph_states[run_id] = dict(state)
            self.repository.traces[run_id].checkpoints = state.get("checkpoints", [])
            await self._emit(
                run_id,
                request.project_id,
                "node_progress",
                GraphNodeName.CLARIFY_IF_REQUIRED,
                AgentName.REQUIREMENT_ANALYST,
                AgentStatus.DONE,
                "More sourcing details are required before supplier research can continue.",
                {
                    "requirements": state.get("requirements"),
                    "clarification": state.get("clarification"),
                },
            )
            return state
        state = await self.create_research_plan(state)
        market, rag, product, suppliers = await asyncio.gather(
            self.market_research(state),
            self.rag_retrieval(state),
            self.product_analysis(state),
            self.supplier_search(state),
        )
        state.update(market)
        state.update(rag)
        state.update(product)
        state.update(suppliers)
        state = await self.verify_and_score_evidence(state)
        state = await self.compare_products_and_suppliers(state)
        state = await self.generate_recommendation_report(state)
        state = await self.create_rfq(state)
        state = await self.human_approval(state)
        state = await self.persist_memory_and_run_trace(state)
        return state

    async def ingest_input(self, state: ProcurementGraphState, request: StartRunRequest) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.INGEST_INPUT, AgentName.ORCHESTRATOR)
        artifact = await self.document_service.register_artifact(state["project_id"], request.input)
        state["artifact"] = artifact.model_dump(mode="json")
        self._checkpoint(state, "ingest_input")
        await self._node_done(state, GraphNodeName.INGEST_INPUT, AgentName.ORCHESTRATOR)
        return state

    async def understand_requirements(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.UNDERSTAND_REQUIREMENTS, AgentName.REQUIREMENT_ANALYST)
        requirement = await self.requirement_service.extract(state["project_id"], state.get("input_text", ""))
        state["requirements"] = requirement.model_dump(mode="json")
        self._checkpoint(state, "understand_requirements")
        await self._node_done(state, GraphNodeName.UNDERSTAND_REQUIREMENTS, AgentName.REQUIREMENT_ANALYST)
        return state

    async def clarify_if_required(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.CLARIFY_IF_REQUIRED, AgentName.REQUIREMENT_ANALYST)
        requirement = self.repository.requirements[state["requirements"]["requirement_id"]]
        clarification = await self.requirement_service.clarify(requirement)
        state["clarification"] = clarification.model_dump(mode="json")
        self._checkpoint(state, "clarify_if_required")
        await self._node_done(state, GraphNodeName.CLARIFY_IF_REQUIRED, AgentName.REQUIREMENT_ANALYST)
        return state

    async def create_research_plan(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.CREATE_RESEARCH_PLAN, AgentName.MARKET_RESEARCHER)
        if state.get("requirements", {}).get("workflow_domain") == "general_business":
            plan = ResearchPlan(
                plan_id=new_id("plan"),
                run_id=state["run_id"],
                objectives=[
                    "Clarify the business idea",
                    "Identify a narrow target customer",
                    "Define validation and launch steps",
                    "Surface risks and missing evidence",
                ],
                queries=[state.get("input_text", "business plan")],
                required_sources=["customer interviews", "competitor research", "pricing evidence"],
                parallel_tasks=["market_research", "rag_retrieval", "product_analysis"],
                risk_checks=["unsupported market size", "unclear buyer", "unverified pricing", "regulated advice"],
            )
            state["research_plan"] = plan.model_dump(mode="json")
            self._checkpoint(state, "create_research_plan")
            await self._node_done(state, GraphNodeName.CREATE_RESEARCH_PLAN, AgentName.MARKET_RESEARCHER)
            return state

        plan = ResearchPlan(
            plan_id=new_id("plan"),
            run_id=state["run_id"],
            objectives=["Validate demand signals", "Find suppliers", "Check evidence gaps"],
            queries=["insulated stainless steel bottles gym merch suppliers"],
            required_sources=["catalogue", "certificate", "review"],
            parallel_tasks=["market_research", "rag_retrieval", "product_analysis", "supplier_search"],
            risk_checks=["missing certificates", "MOQ mismatch", "lead time risk"],
        )
        state["research_plan"] = plan.model_dump(mode="json")
        self._checkpoint(state, "create_research_plan")
        await self._node_done(state, GraphNodeName.CREATE_RESEARCH_PLAN, AgentName.MARKET_RESEARCHER)
        return state

    async def market_research(self, state: ProcurementGraphState) -> ProcurementGraphState:
        findings = await self.research_service.product_research(state["project_id"], "insulated bottle sourcing")
        return {"market_research": [item.model_dump(mode="json") for item in findings]}

    async def rag_retrieval(self, state: ProcurementGraphState) -> ProcurementGraphState:
        result = await self.rag_service.query(
            RetrievalQuery(
                query="insulated stainless steel bottles custom logo certificates",
                project_id=state["project_id"],
                top_k=5,
                rerank=True,
            )
        )
        return {"rag_retrieval": result.model_dump(mode="json")}

    async def product_analysis(self, state: ProcurementGraphState) -> ProcurementGraphState:
        brief = await self.research_service.product_brief(state["project_id"])
        return {"product_analysis": brief.model_dump(mode="json")}

    async def supplier_search(self, state: ProcurementGraphState) -> ProcurementGraphState:
        result = await self.supplier_service.search(SupplierSearchFilters(max_moq=5000, min_rating=4.0))
        return {"suppliers": [item.model_dump(mode="json") for item in result.suppliers]}

    async def verify_and_score_evidence(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.VERIFY_AND_SCORE_EVIDENCE, AgentName.VERIFIER)
        suppliers = [self.repository.suppliers[item["supplier_id"]] for item in state["suppliers"]]
        verification, scores = await self.supplier_service.verify_and_score(suppliers)
        state["verification"] = verification.model_dump(mode="json")
        state["supplier_scores"] = [score.model_dump(mode="json") for score in scores]
        self._checkpoint(state, "verify_and_score_evidence")
        await self._node_done(state, GraphNodeName.VERIFY_AND_SCORE_EVIDENCE, AgentName.VERIFIER)
        return state

    async def compare_products_and_suppliers(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.COMPARE_PRODUCTS_AND_SUPPLIERS, AgentName.COMPARISON_ANALYST)
        comparison = await self.comparison_service.compare(
            ComparisonRequest(
                project_id=state["project_id"],
                supplier_ids=[item["supplier_id"] for item in state["suppliers"]],
                rubric=ComparisonRubric(rubric_id="default_rubric"),
                idempotency_key=f"{state['run_id']}:comparison",
            )
        )
        state["comparison"] = comparison.model_dump(mode="json")
        self._checkpoint(state, "compare_products_and_suppliers")
        await self._node_done(state, GraphNodeName.COMPARE_PRODUCTS_AND_SUPPLIERS, AgentName.COMPARISON_ANALYST)
        return state

    async def generate_recommendation_report(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.GENERATE_RECOMMENDATION_REPORT, AgentName.REVIEWER_GUARDRAIL)
        ranked = state["comparison"]["ranked_suppliers"]
        claim = EvidenceClaim(
            claim_id=new_id("claim_report"),
            text=(
                "AtlasDrink is the top mock supplier because it fits MOQ, lead time, "
                "customization, and available LFGB evidence."
            ),
            label=EvidenceLabel.AGENT_INFERENCE,
            citations=[],
            confidence=0.78,
        )
        missing = EvidenceClaim(
            claim_id=new_id("claim_missing"),
            text="FDA certificate evidence is missing and must be requested before relying on that certification.",
            label=EvidenceLabel.MISSING_EVIDENCE,
            citations=[],
            confidence=0.86,
            missing_evidence_reason="The seeded certificate packet explicitly lacks FDA evidence.",
        )
        report = RecommendationReport(
            report_id=new_id("report"),
            project_id=state["project_id"],
            executive_summary=[claim],
            recommended_suppliers=[ranked[0]["supplier_id"]] if ranked else [],
            comparison_id=state["comparison"]["comparison_id"],
            risks=[missing],
            missing_evidence=[missing],
        )
        state["recommendation_report"] = report.model_dump(mode="json")
        self._checkpoint(state, "generate_recommendation_report")
        await self._node_done(state, GraphNodeName.GENERATE_RECOMMENDATION_REPORT, AgentName.REVIEWER_GUARDRAIL)
        return state

    async def generate_business_report(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.GENERATE_BUSINESS_REPORT, AgentName.PRODUCT_STRATEGIST)
        report = await self.research_service.business_report(state["project_id"], state.get("input_text", ""))
        state["business_report"] = report.model_dump(mode="json")
        self._checkpoint(state, "generate_business_report")
        await self._emit(
            state["run_id"],
            state["project_id"],
            "node_progress",
            GraphNodeName.GENERATE_BUSINESS_REPORT,
            AgentName.PRODUCT_STRATEGIST,
            AgentStatus.DONE,
            "Business strategy report generated with labeled assumptions and missing evidence.",
            {"business_report": state.get("business_report")},
        )
        await self._node_done(state, GraphNodeName.GENERATE_BUSINESS_REPORT, AgentName.PRODUCT_STRATEGIST)
        return state

    async def create_rfq(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.CREATE_RFQ, AgentName.RFQ_SPECIALIST)
        rfq = await self.rfq_service.create(
            RFQCreateRequest(
                project_id=state["project_id"],
                requirement_id=state["requirements"]["requirement_id"],
                supplier_ids=state["recommendation_report"]["recommended_suppliers"],
                comparison_id=state["comparison"]["comparison_id"],
                idempotency_key=f"{state['run_id']}:rfq",
            )
        )
        state["rfq"] = rfq.model_dump(mode="json")
        self._checkpoint(state, "create_rfq")
        await self._node_done(state, GraphNodeName.CREATE_RFQ, AgentName.RFQ_SPECIALIST)
        return state

    async def human_approval(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.HUMAN_APPROVAL, AgentName.REVIEWER_GUARDRAIL)
        draft_request = MessageDraftRequest(
            project_id=state["project_id"],
            supplier_id=state["rfq"]["supplier_ids"][0],
            rfq_id=state["rfq"]["rfq_id"],
            purpose="rfq",
            idempotency_key=f"{state['run_id']}:message-draft",
        )
        draft = await self.message_service.draft(draft_request)
        state["message_draft"] = draft.model_dump(mode="json")
        payload = {"message_id": draft.message_id, "subject": draft.subject, "body": draft.body}
        approval = await self.approval_service.create(
            ApprovalRequestCreate(
                project_id=state["project_id"],
                run_id=state["run_id"],
                action_type="send_supplier_message",
                summary="Approve mock supplier RFQ message send.",
                payload=payload,
                risk_summary=[],
                idempotency_key=f"{state['run_id']}:approval",
            )
        )
        state["approval"] = approval.model_dump(mode="json")
        self.repository.runs[state["run_id"]].status = "waiting_for_approval"
        self.repository.runs[state["run_id"]].current_node = GraphNodeName.HUMAN_APPROVAL
        self._checkpoint(state, "human_approval")
        self.repository.graph_states[state["run_id"]] = dict(state)
        await self._emit(
            state["run_id"],
            state["project_id"],
            "approval_required",
            GraphNodeName.HUMAN_APPROVAL,
            AgentName.REVIEWER_GUARDRAIL,
            AgentStatus.WAITING_FOR_APPROVAL,
            "Graph interrupted before any supplier message can be sent.",
        )
        return state

    async def resume_after_approval(self, run_id: str) -> ProcurementGraphState:
        stored = self.repository.graph_states.get(run_id)
        if not stored:
            raise ValueError("No paused graph state found for run")
        state = cast(ProcurementGraphState, dict(stored))
        approval_id = state["approval"]["approval_id"]
        approval = self.repository.approvals[approval_id]
        if approval.status != "approved":
            await self._emit(
                state["run_id"],
                state["project_id"],
                "node_progress",
                GraphNodeName.HUMAN_APPROVAL,
                AgentName.REVIEWER_GUARDRAIL,
                AgentStatus.WAITING_FOR_APPROVAL,
                "Approval is still pending or was not approved.",
            )
            return state
        state["approval"] = approval.model_dump(mode="json")
        state = await self.draft_or_send_supplier_message(state)
        state = await self.persist_memory_and_run_trace(state)
        self.repository.runs[run_id].status = "completed"
        self.repository.runs[run_id].current_node = GraphNodeName.PERSIST_MEMORY_AND_RUN_TRACE
        await self._emit(
            state["run_id"],
            state["project_id"],
            "run_completed",
            GraphNodeName.PERSIST_MEMORY_AND_RUN_TRACE,
            AgentName.ORCHESTRATOR,
            AgentStatus.DONE,
            "Workflow completed after approved mock supplier message send.",
        )
        self.repository.graph_states[run_id] = dict(state)
        return state

    async def draft_or_send_supplier_message(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(
            state,
            GraphNodeName.DRAFT_OR_SEND_SUPPLIER_MESSAGE,
            AgentName.COMMUNICATIONS_AGENT,
        )
        draft = state["message_draft"]
        approval = state["approval"]
        result = await self.message_service.send(
            SendMessageRequest(
                message_id=draft["message_id"],
                approval_id=approval["approval_id"],
                idempotency_key=f"{state['run_id']}:message-send",
            )
        )
        state["message_send_result"] = result.model_dump(mode="json")
        state["message_draft"] = self.repository.messages[draft["message_id"]].model_dump(mode="json")
        self._checkpoint(state, "draft_or_send_supplier_message")
        await self._node_done(
            state,
            GraphNodeName.DRAFT_OR_SEND_SUPPLIER_MESSAGE,
            AgentName.COMMUNICATIONS_AGENT,
        )
        return state

    async def persist_memory_and_run_trace(self, state: ProcurementGraphState) -> ProcurementGraphState:
        await self._node_start(state, GraphNodeName.PERSIST_MEMORY_AND_RUN_TRACE, AgentName.ORCHESTRATOR)
        trace = self.repository.traces[state["run_id"]]
        trace.checkpoints = state.get("checkpoints", [])
        if self.repository.runs[state["run_id"]].status != "completed":
            self.repository.runs[state["run_id"]].current_node = GraphNodeName.HUMAN_APPROVAL
        self._checkpoint(state, "persist_memory_and_run_trace")
        await self._node_done(state, GraphNodeName.PERSIST_MEMORY_AND_RUN_TRACE, AgentName.ORCHESTRATOR)
        return state

    async def _node_start(self, state: ProcurementGraphState, node: GraphNodeName, agent: AgentName) -> None:
        self.repository.runs[state["run_id"]].current_node = node
        await self._emit(state["run_id"], state["project_id"], "node_started", node, agent, AgentStatus.THINKING)

    async def _node_done(self, state: ProcurementGraphState, node: GraphNodeName, agent: AgentName) -> None:
        await self._emit(state["run_id"], state["project_id"], "node_completed", node, agent, AgentStatus.DONE)

    async def _emit(
        self,
        run_id: str,
        project_id: str,
        event_type: str,
        node: GraphNodeName | None,
        agent: AgentName | None,
        status: AgentStatus | None = None,
        message: str | None = None,
        payload: dict[str, Any] | None = None,
    ) -> None:
        await self.trace.emit(run_id, project_id, event_type, node, agent, status, message, payload)

    def _checkpoint(self, state: ProcurementGraphState, node: str) -> None:
        snapshot: dict[str, Any] = {"node": node, "state_keys": sorted(state.keys())}
        for key in (
            "requirements",
            "clarification",
            "research_plan",
            "verification",
            "comparison",
            "recommendation_report",
            "business_report",
            "rfq",
            "approval",
            "message_draft",
            "message_send_result",
        ):
            if key in state:
                snapshot[key] = state[key]
        state.setdefault("checkpoints", []).append(snapshot)
