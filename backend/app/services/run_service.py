from app.graphs.workflow import WorkflowRunner
from app.repositories.memory import InMemoryRepository, new_id
from app.schemas.common import GraphNodeName
from app.schemas.runs import AgentRun, AgentRunTrace, StartRunRequest


class RunService:
    def __init__(self, repository: InMemoryRepository, workflow_runner: WorkflowRunner) -> None:
        self.repository = repository
        self.workflow_runner = workflow_runner

    async def start(self, request: StartRunRequest) -> AgentRun:
        run = AgentRun(
            run_id=new_id("run"),
            project_id=request.project_id,
            status="running",
            current_node=GraphNodeName.INGEST_INPUT,
        )
        trace = AgentRunTrace(trace_id=new_id("trace"), run_id=run.run_id)
        self.repository.runs[run.run_id] = run
        self.repository.traces[run.run_id] = trace
        await self.workflow_runner.run(run.run_id, request)
        return self.repository.runs[run.run_id]

    async def get(self, run_id: str) -> AgentRun | None:
        return self.repository.runs.get(run_id)

    async def resume_after_approval(self, run_id: str) -> AgentRun | None:
        run = self.repository.runs.get(run_id)
        if not run:
            return None
        await self.workflow_runner.resume_after_approval(run_id)
        return self.repository.runs[run_id]

    async def trace(self, run_id: str) -> AgentRunTrace | None:
        return self.repository.traces.get(run_id)
