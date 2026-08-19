from fastapi.testclient import TestClient


def test_primary_workflow_reaches_approval_interrupt(client: TestClient) -> None:
    response = client.post(
        "/api/projects/proj_demo/runs",
        json={
            "project_id": "proj_demo",
            "input": {
                "type": "text",
                "content": "Find suppliers for 5,000 custom insulated stainless steel bottles for gyms in the US.",
                "idempotency_key": "workflow-artifact",
            },
            "mock_mode": True,
            "idempotency_key": "workflow-run",
        },
    )
    assert response.status_code == 200
    run = response.json()
    assert run["status"] == "waiting_for_approval"
    assert run["current_node"] == "human_approval"

    trace_response = client.get(f"/api/runs/{run['run_id']}/trace")
    assert trace_response.status_code == 200
    trace = trace_response.json()
    event_types = [event["type"] for event in trace["events"]]
    assert "approval_required" in event_types
    assert trace["checkpoints"]


def test_workflow_resumes_only_after_approval(client: TestClient) -> None:
    start_response = client.post(
        "/api/projects/proj_demo/runs",
        json={
            "project_id": "proj_demo",
            "input": {
                "type": "text",
                "content": ("Find suppliers for 5,000 custom insulated stainless steel bottles for gyms in the US."),
                "idempotency_key": "workflow-resume-artifact",
            },
            "mock_mode": True,
            "idempotency_key": "workflow-resume-run",
        },
    )
    assert start_response.status_code == 200
    run = start_response.json()

    pending_resume = client.post(f"/api/runs/{run['run_id']}/resume")
    assert pending_resume.status_code == 200
    assert pending_resume.json()["status"] == "waiting_for_approval"

    approvals = client.get(f"/api/approvals?run_id={run['run_id']}").json()
    assert len(approvals) == 1
    approval = approvals[0]

    decision = client.post(
        f"/api/approvals/{approval['approval_id']}/decision",
        json={
            "approval_id": approval["approval_id"],
            "status": "approved",
            "decided_by": "profile_demo",
            "comment": "Approved for mock send.",
            "idempotency_key": "workflow-resume-approval",
        },
    )
    assert decision.status_code == 200

    completed_resume = client.post(f"/api/runs/{run['run_id']}/resume")
    assert completed_resume.status_code == 200
    assert completed_resume.json()["status"] == "completed"

    messages = client.get("/api/messages/drafts?project_id=proj_demo").json()
    assert any(message["status"] == "sent_mock" for message in messages)

    trace_payload = client.get(f"/api/runs/{run['run_id']}/trace").json()
    event_types = [event["type"] for event in trace_payload["events"]]
    assert "run_completed" in event_types
    checkpoints = trace_payload["checkpoints"]
    assert checkpoints
