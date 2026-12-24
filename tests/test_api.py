from fastapi.testclient import TestClient

from app.api import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.json() == {"ok": True}


def test_chat_and_approve():
    response = client.post(
        "/chat",
        json={
            "thread_id": "api1",
            "message": (
                "send WhatsApp for TEST123: "
                "Your delivery was unsuccessful"
            ),
        },
    ).json()

    assert response["pending_action"] is not None
    assert response["pending_action"]["name"] == "send_whatsapp_template"

    response = client.post(
        "/approve",
        json={"thread_id": "api1", "approve": True},
    ).json()

    assert response["pending_action"] is None
    assert response["reply"]
















