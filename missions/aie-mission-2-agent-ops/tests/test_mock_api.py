import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from fastapi.testclient import TestClient
from mock_api.main import app, RECORDS

c = TestClient(app)

def test_health():
    assert c.get("/health").json()["ok"]

def test_refund_is_idempotent():
    txn = next(k for k, r in RECORDS.items() if r["refunded"] == "no")
    body = dict(txn_id=txn, amount=1, reason="test", idempotency_key="k-1")
    first, second = c.post("/refunds", json=body).json(), c.post("/refunds", json=body).json()
    assert first["refund_id"] == second["refund_id"]

def test_cannot_refund_twice():
    txn = next(k for k, r in RECORDS.items() if r["refunded"] == "yes")
    r = c.post("/refunds", json=dict(txn_id=txn, amount=1, reason="x", idempotency_key="k-2"))
    assert r.status_code == 409
