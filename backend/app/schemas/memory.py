from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field

from app.schemas.common import Citation, utc_now


class MemoryRecord(BaseModel):
    memory_id: str
    project_id: str
    run_id: str | None = None
    kind: Literal[
        "requirement",
        "decision",
        "supplier_shortlist",
        "rfq",
        "approval",
        "run_summary",
        "workflow_template",
    ]
    content: dict[str, Any]
    citations: list[Citation] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=utc_now)
