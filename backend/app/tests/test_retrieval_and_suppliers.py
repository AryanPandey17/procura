from fastapi.testclient import TestClient


def test_rag_retrieval_returns_citations(client: TestClient) -> None:
    response = client.post(
        "/api/projects/proj_demo/retrieval/query",
        json={
            "query": "custom logo insulated bottle LFGB",
            "project_id": "proj_demo",
            "filters": {},
            "top_k": 3,
            "rerank": True,
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["chunks"]
    assert payload["citations"]
    assert payload["citations"][0]["doc_id"]
    assert payload["citations"][0]["chunk_id"]


def test_supplier_search_and_verify(client: TestClient) -> None:
    response = client.get("/api/projects/proj_demo/suppliers?max_moq=5000&min_rating=4")
    assert response.status_code == 200
    suppliers = response.json()["suppliers"]
    assert suppliers[0]["supplier_id"] == "supplier_atlasdrink"

    verify = client.post(
        "/api/projects/proj_demo/suppliers/verify",
        json=["supplier_atlasdrink"],
    )
    assert verify.status_code == 200
    verification, scores = verify.json()
    assert verification["unsupported_claims"]
    assert scores[0]["component_scores"]["missing_evidence_rate"] > 0
