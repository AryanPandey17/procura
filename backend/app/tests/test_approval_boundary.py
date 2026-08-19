from fastapi.testclient import TestClient


def test_message_send_requires_matching_approval(client: TestClient) -> None:
    draft_response = client.post(
        "/api/messages/drafts",
        json={
            "project_id": "proj_demo",
            "supplier_id": "supplier_atlasdrink",
            "rfq_id": None,
            "purpose": "inquiry",
            "idempotency_key": "draft-approval-test",
        },
    )
    assert draft_response.status_code == 200
    draft = draft_response.json()

    rejected_send = client.post(
        f"/api/messages/{draft['message_id']}/send",
        json={
            "message_id": draft["message_id"],
            "approval_id": "approval_missing",
            "idempotency_key": "send-without-approval",
        },
    )
    assert rejected_send.status_code == 403

    approval_response = client.post(
        "/api/approvals",
        json={
            "project_id": "proj_demo",
            "run_id": None,
            "action_type": "send_supplier_message",
            "summary": "Approve mock send",
            "payload": {
                "message_id": draft["message_id"],
                "subject": draft["subject"],
                "body": draft["body"],
            },
            "risk_summary": [],
            "idempotency_key": "approval-create-send-test",
        },
    )
    assert approval_response.status_code == 200
    approval = approval_response.json()

    decision_response = client.post(
        f"/api/approvals/{approval['approval_id']}/decision",
        json={
            "approval_id": approval["approval_id"],
            "status": "approved",
            "decided_by": "profile_demo",
            "comment": "Approved for mock send.",
            "idempotency_key": "approval-decision-send-test",
        },
    )
    assert decision_response.status_code == 200

    send_response = client.post(
        f"/api/messages/{draft['message_id']}/send",
        json={
            "message_id": draft["message_id"],
            "approval_id": approval["approval_id"],
            "idempotency_key": "send-with-approval",
        },
    )
    assert send_response.status_code == 200
    assert send_response.json()["status"] == "sent_mock"
