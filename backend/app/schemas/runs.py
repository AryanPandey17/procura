from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field

from app.schemas.artifacts import IngestInputRequest
from app.schemas.common import AgentName, AgentStatus, GraphNodeName, TokenUsage, utc_now


class StartRunRequest(BaseModel):
    project_id: str
    input: IngestInputRequest
    mock_mode: bool = True
    idempotency_key: str


class RunEvent(BaseModel):
    event_id: str
    run_id: str
    project_id: str
    timestamp: datetime = Field(default_factory=utc_now)
    type: Literal[
        "run_started",
        "node_started",
        "node_progress",
        "tool_call_started",
        "tool_call_completed",
        "citation_added",
        "approval_required",
        "node_completed",
        "node_failed",
        "retry_scheduled",
        "run_completed",
        "run_failed",
    ]
    node: GraphNodeName | None = None
    agent: AgentName | None = None
    status: AgentStatus | None = None
    message: str | None = None
    payload: dict[str, Any] | None = None
    latency_ms: int | None = None
    token_usage: TokenUsage | None = None


class ToolCallRecord(BaseModel):
    tool_call_id: str
    run_id: str
    node: GraphNodeName
    agent: AgentName
    tool_name: str
    input_summary: str
    output_summary: str | None = None
    status: Literal["started", "completed", "failed", "timeout"]
    latency_ms: int | None = None
    error: dict[str, Any] | None = None
    created_at: datetime = Field(default_factory=utc_now)


class AgentRun(BaseModel):
    run_id: str
    project_id: str
    workflow_name: Literal["primary_business_workflow", "primary_sourcing_workflow"] = "primary_business_workflow"
    status: Literal["queued", "running", "waiting_for_approval", "completed", "failed"] = "queued"
    current_node: GraphNodeName | None = None
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)


class AgentRunTrace(BaseModel):
    trace_id: str
    run_id: str
    events: list[RunEvent] = Field(default_factory=list)
    tool_calls: list[ToolCallRecord] = Field(default_factory=list)
    checkpoints: list[dict[str, Any]] = Field(default_factory=list)
