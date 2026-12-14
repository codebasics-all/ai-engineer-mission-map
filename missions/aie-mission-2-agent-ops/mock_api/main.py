"""A mock of the company's system of record. It works out of the box.
Run: uvicorn mock_api.main:app --reload
Your agent calls these endpoints as tools.
"""
import csv, json, os, uuid
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

DOMAIN = os.getenv("DOMAIN", "retail")
DATA = Path(__file__).resolve().parents[1] / "data" / DOMAIN
RECORDS = {r["txn_id"]: r for r in csv.DictReader(open(DATA / "records.csv"))}
CUSTOMERS = {c["customer_id"]: c for c in csv.DictReader(open(DATA / "customers.csv"))}
POLICY = json.load(open(DATA / "policy.json"))
REFUNDS: dict[str, dict] = {}
ESCALATIONS: list[dict] = []

app = FastAPI(title=f"Mock system of record ({DOMAIN})")

class RefundIn(BaseModel):
    txn_id: str
    amount: int = Field(gt=0)
    reason: str
    idempotency_key: str

class EscalationIn(BaseModel):
    ticket_id: str
    reason: str
    priority: str = Field(pattern="^(P1|P2|P3)$")

@app.get("/health")
def health():
    return {"ok": True, "domain": DOMAIN, "records": len(RECORDS)}

@app.get("/records/{txn_id}")
def get_record(txn_id: str):
    if txn_id not in RECORDS:
        raise HTTPException(404, f"No record {txn_id}")
    return RECORDS[txn_id]

@app.get("/customers/{customer_id}")
def get_customer(customer_id: str):
    if customer_id not in CUSTOMERS:
        raise HTTPException(404, f"No customer {customer_id}")
    return CUSTOMERS[customer_id]

@app.get("/policy")
def get_policy():
    return POLICY

@app.post("/refunds", status_code=201)
def create_refund(body: RefundIn):
    if body.idempotency_key in REFUNDS:          # safe to retry
        return REFUNDS[body.idempotency_key]
    rec = RECORDS.get(body.txn_id)
    if not rec:
        raise HTTPException(404, f"No record {body.txn_id}")
    if rec["refunded"] == "yes":
        raise HTTPException(409, "Already refunded")
    if body.amount > int(rec["amount"]):
        raise HTTPException(400, "Refund is larger than the original amount")
    refund = {"refund_id": f"RF-{uuid.uuid4().hex[:8]}", "txn_id": body.txn_id, "amount": body.amount, "status": "processed"}
    rec["refunded"] = "yes"; REFUNDS[body.idempotency_key] = refund
    return refund

@app.post("/escalations", status_code=201)
def create_escalation(body: EscalationIn):
    item = {"escalation_id": f"ES-{len(ESCALATIONS)+1:04d}", **body.model_dump()}
    ESCALATIONS.append(item)
    return item
