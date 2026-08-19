from fastapi.testclient import TestClient


def test_text_upload_indexes_chunks(client: TestClient) -> None:
    response = client.post(
        "/api/projects/proj_demo/uploads",
        files={
            "file": (
                "supplier-note.txt",
                b"This supplier note says custom bottles need durable coating and logo proofing.",
                "text/plain",
            )
        },
    )
    assert response.status_code == 201
    artifact = response.json()
    assert artifact["status"] == "ingested"

    retrieval = client.post(
        "/api/projects/proj_demo/retrieval/query",
        json={
            "query": "durable coating logo proofing",
            "project_id": "proj_demo",
            "filters": {"doc_type": ["text"]},
            "top_k": 5,
            "rerank": True,
        },
    )
    assert retrieval.status_code == 200
    assert any("durable coating" in chunk["text"] for chunk in retrieval.json()["chunks"])
