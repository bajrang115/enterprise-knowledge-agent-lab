from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_chat_returns_stub_answer():
    response = client.post(
        "/chat",
        json={"message": "How do I request access?"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "answer": "Received your question: How do I request access?",
        "citations": [],
    }


def test_chat_rejects_empty_message():
    response = client.post("/chat", json={"message": ""})

    assert response.status_code == 422
