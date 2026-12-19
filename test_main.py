from fastapi.testclient import TestClient
import main
from ai_service import AnalysisResult

client = TestClient(main.app)

def test_home():
    response = client.get("/")


    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to ReplyPilot"
    }

def test_empty_message():
    response = client.post(
        "/analyze",
        json={"message": ""}
    )

    assert response.status_code ==422

def test_whitespace_message():
    response = client.post(
        "/analyze",
        json={"message": "   "}
    )

    assert response.status_code == 422

def test_missing_message():
    response = client.post(
        "/analyze",
        json={}
    )

    assert response.status_code ==422

def test_analyze_success(monkeypatch):

    def fake_analyze(message):
        return AnalysisResult(
            category="shipping",
            priority="medium",
            language="English",
            suggested_reply="Could you provide your order number?"
        )

    monkeypatch.setattr(
        main,
        "analyze_message",
        fake_analyze
    )

    response = client.post(
        "/analyze",
        json={"message": "My order has not arrived."}
    )

    assert response.status_code == 200
    assert response.json()["category"] == "shipping"