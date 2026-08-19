from fastapi.testclient import TestClient


def test_general_business_prompt_generates_business_report(client: TestClient) -> None:
    response = client.post(
        "/api/projects/proj_demo/runs",
        json={
            "project_id": "proj_demo",
            "input": {
                "type": "text",
                "content": "How to start a new ai business?",
                "idempotency_key": "business-artifact",
            },
            "mock_mode": True,
            "idempotency_key": "business-run",
        },
    )
    assert response.status_code == 200
    run = response.json()
    assert run["status"] == "completed"
    assert run["workflow_name"] == "primary_business_workflow"

    trace = client.get(f"/api/runs/{run['run_id']}/trace").json()
    assert trace["checkpoints"][-1]["business_report"]["title"]
    progress_events = [event for event in trace["events"] if event["type"] == "node_progress"]
    assert progress_events[-1]["payload"]["business_report"]["next_actions"]


def test_incomplete_sourcing_prompt_surfaces_clarification_payload(client: TestClient) -> None:
    response = client.post(
        "/api/projects/proj_demo/runs",
        json={
            "project_id": "proj_demo",
            "input": {
                "type": "text",
                "content": "Find suppliers for custom insulated bottles",
                "idempotency_key": "clarification-artifact",
            },
            "mock_mode": True,
            "idempotency_key": "clarification-run",
        },
    )
    assert response.status_code == 200
    run = response.json()
    assert run["current_node"] == "clarify_if_required"
    assert run["workflow_name"] == "primary_sourcing_workflow"

    trace = client.get(f"/api/runs/{run['run_id']}/trace").json()
    progress_events = [event for event in trace["events"] if event["type"] == "node_progress"]
    assert progress_events
    assert progress_events[-1]["payload"]["clarification"]["needs_clarification"] is True
    assert trace["checkpoints"][-1]["clarification"]["questions"]
