from fastapi.testclient import TestClient
from app.main import app

c = TestClient(app)

def test_health():
    assert c.get("/health").json() == {"ok": True}

def test_predict():
    r = c.post("/predict", json={"text": "payment failed for ORD-1"})
    assert r.status_code == 200 and "label" in r.json()

def test_rejects_empty_text():
    assert c.post("/predict", json={"text": ""}).status_code == 422

def test_metrics_exposed():
    c.get("/health")
    assert "app_requests_total" in c.get("/metrics").text
