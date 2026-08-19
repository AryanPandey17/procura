from collections.abc import AsyncIterator

from fastapi import APIRouter, Depends, HTTPException, status
from starlette.responses import StreamingResponse

from app.dependencies import run_service
from app.schemas.requirements import ClarificationAnswerRequest
from app.schemas.runs import AgentRun, AgentRunTrace, RunEvent, StartRunRequest
from app.services.run_service import RunService

router = APIRouter(tags=["runs"])


@router.post("/projects/{project_id}/runs", response_model=AgentRun)
async def start_run(
    project_id: str,
    request: StartRunRequest,
    service: RunService = Depends(run_service),
) -> AgentRun:
    normalized = request.model_copy(update={"project_id": project_id})
    return await service.start(normalized)


@router.get("/runs/{run_id}", response_model=AgentRun)
async def get_run(run_id: str, service: RunService = Depends(run_service)) -> AgentRun:
    run = await service.get(run_id)
    if not run:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Run not found")
    return run


@router.post("/runs/{run_id}/clarifications", response_model=AgentRun)
async def submit_clarification(
    run_id: str,
    request: ClarificationAnswerRequest,
    service: RunService = Depends(run_service),
) -> AgentRun:
    run = await service.get(run_id)
    if not run:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Run not found")
    return run


@router.post("/runs/{run_id}/resume", response_model=AgentRun)
async def resume_run(run_id: str, service: RunService = Depends(run_service)) -> AgentRun:
    run = await service.resume_after_approval(run_id)
    if not run:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Run not found")
    return run


@router.get("/runs/{run_id}/events", response_model=None)
async def run_events(run_id: str, service: RunService = Depends(run_service)) -> StreamingResponse:
    repository = service.repository

    async def event_stream() -> AsyncIterator[str]:
        for event in repository.run_events.get(run_id, []):
            yield f"data: {event.model_dump_json()}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")


@router.get("/runs/{run_id}/trace", response_model=AgentRunTrace)
async def run_trace(run_id: str, service: RunService = Depends(run_service)) -> AgentRunTrace:
    trace = await service.trace(run_id)
    if not trace:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Trace not found")
    return trace


@router.get("/runs/{run_id}/events/snapshot", response_model=list[RunEvent])
async def run_event_snapshot(run_id: str, service: RunService = Depends(run_service)) -> list[RunEvent]:
    return service.repository.run_events.get(run_id, [])
