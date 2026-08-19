from typing import Any, TypedDict


class ProcurementGraphState(TypedDict, total=False):
    run_id: str
    project_id: str
    input_text: str
    artifact: dict[str, Any]
    requirements: dict[str, Any]
    clarification: dict[str, Any]
    research_plan: dict[str, Any]
    market_research: list[dict[str, Any]]
    rag_retrieval: dict[str, Any]
    product_analysis: dict[str, Any]
    suppliers: list[dict[str, Any]]
    verification: dict[str, Any]
    supplier_scores: list[dict[str, Any]]
    comparison: dict[str, Any]
    recommendation_report: dict[str, Any]
    business_report: dict[str, Any]
    rfq: dict[str, Any]
    approval: dict[str, Any]
    message_draft: dict[str, Any]
    message_send_result: dict[str, Any]
    checkpoints: list[dict[str, Any]]
