"""Thin wrappers around the mock API. Done for you. Turn these into agent tools."""
import os, httpx
from dotenv import load_dotenv
load_dotenv()
API = os.getenv("MOCK_API_URL", "http://127.0.0.1:8000")

def get_record(txn_id: str) -> dict:
    r = httpx.get(f"{API}/records/{txn_id}", timeout=10); r.raise_for_status(); return r.json()

def get_policy() -> dict:
    return httpx.get(f"{API}/policy", timeout=10).json()

def issue_refund(txn_id: str, amount: int, reason: str, idempotency_key: str) -> dict:
    r = httpx.post(f"{API}/refunds", json=dict(txn_id=txn_id, amount=amount, reason=reason, idempotency_key=idempotency_key), timeout=10)
    r.raise_for_status(); return r.json()

def escalate(ticket_id: str, reason: str, priority: str = "P2") -> dict:
    r = httpx.post(f"{API}/escalations", json=dict(ticket_id=ticket_id, reason=reason, priority=priority), timeout=10)
    r.raise_for_status(); return r.json()
