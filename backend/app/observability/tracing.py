from typing import Any

from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.common import AgentName, AgentStatus, GraphNodeName
from app.schemas.runs import RunEvent


class TraceService:
    def __init__(self, repository: InMemoryRepository) -> None:
        self.repository = repository

    async def emit(
        self,
        run_id: str,
        project_id: str,
        event_type: str,
        node: GraphNodeName | None = None,
        agent: AgentName | None = None,
        status: AgentStatus | None = None,
        message: str | None = None,
        payload: dict[str, Any] | None = None,
    ) -> RunEvent:
        event = RunEvent(
            event_id=new_id("event"),
            run_id=run_id,
            project_id=project_id,
            type=event_type,  # type: ignore[arg-type]
            node=node,
            agent=agent,
            status=status,
            message=message,
            payload=payload,
        )
        self.repository.add_event(event)
        return event
