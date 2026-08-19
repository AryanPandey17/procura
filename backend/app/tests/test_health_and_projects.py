from fastapi.testclient import TestClient


def test_health_reports_mock_mode(client: TestClient) -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["mock_mode_available"] is True
    assert payload["missing_required_config"] == []


def test_profile_and_projects(client: TestClient) -> None:
    profile = client.get("/api/auth/profile")
    assert profile.status_code == 200
    assert profile.json()["profile"]["role"] == "owner"

    projects = client.get("/api/projects")
    assert projects.status_code == 200
    assert projects.json()["projects"]

    created = client.post(
        "/api/projects",
        json={
            "name": "Test project",
            "description": "API test",
            "idempotency_key": "test-project-create",
        },
    )
    assert created.status_code == 201
    assert created.json()["name"] == "Test project"
