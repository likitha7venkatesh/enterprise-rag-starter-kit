from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health_check():
  response = client.get("/health")
  assert response.status_code == 200
  assert response.json()["status"] == "ok"


def test_ingest_redacts_pii():
  payload = {"text": "Contact Anna at anna@example.com or 19900101-1234."}
  response = client.post("/ingest", json=payload)
  assert response.status_code == 200
  preview = response.json()["sanitized_preview"]
  assert "[EMAIL]" in preview
  assert "[PERSONAL_ID]" in preview
  assert "anna@example.com" not in preview
