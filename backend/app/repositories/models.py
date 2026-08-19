from pydantic import BaseModel


class TableDefinition(BaseModel):
    name: str
    purpose: str
    rls_required: bool = True
    vector_enabled: bool = False
    storage_backed: bool = False


DATABASE_MODELS: list[TableDefinition] = [
    TableDefinition(name="tenants", purpose="Workspace tenant"),
    TableDefinition(name="profiles", purpose="User profile"),
    TableDefinition(name="projects", purpose="Sourcing workspaces"),
    TableDefinition(name="artifacts", purpose="Uploads, URLs, images and text inputs", storage_backed=True),
    TableDefinition(name="documents", purpose="Normalized ingest records"),
    TableDefinition(
        name="document_chunks",
        purpose="RAG chunks with full-text and vector indexes",
        vector_enabled=True,
    ),
    TableDefinition(name="suppliers", purpose="Supplier master records"),
    TableDefinition(name="supplier_evidence", purpose="Supplier claims and citations"),
    TableDefinition(name="requirements", purpose="Structured requirement sets"),
    TableDefinition(name="research_findings", purpose="Market and opportunity findings"),
    TableDefinition(name="comparisons", purpose="Weighted comparison results"),
    TableDefinition(name="rfqs", purpose="RFQ drafts"),
    TableDefinition(name="message_drafts", purpose="Supplier communication drafts"),
    TableDefinition(name="approvals", purpose="Human approval records"),
    TableDefinition(name="agent_runs", purpose="LangGraph run records"),
    TableDefinition(name="agent_run_events", purpose="Streaming and replay events"),
    TableDefinition(name="tool_calls", purpose="Tool call audit records"),
    TableDefinition(name="memory_records", purpose="Long-term project memory"),
    TableDefinition(name="audit_logs", purpose="State-changing action audit trail"),
]
