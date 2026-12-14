"""Your API. Run it with:

    uvicorn main:app --reload --app-dir src

then open http://127.0.0.1:8000/docs

The routes use your industry's table name, for example /orders (retail, food),
/transactions (finance), /appointments (health), /work_orders (mfg), /leave_requests (hr).
`python -m pytest` tells you what is left to build.
"""
import sqlite3

from fastapi import FastAPI, HTTPException

from config import RECORDS, REPORTS, SPEC
from db import connect

T, KEY = RECORDS["table"], RECORDS["key"]

app = FastAPI(title=f'{SPEC["company"]} API', version="0.1.0")


@app.get("/health")
def health():
    """Done for you."""
    try:
        with connect() as conn:
            n = conn.execute(f"SELECT COUNT(*) FROM {T}").fetchone()[0]
    except sqlite3.OperationalError:
        raise HTTPException(503, "No data yet. Run: python src/load_data.py")
    return {"status": "ok", "company": SPEC["company"], T: n}


# ---------- CRUD ----------

@app.get(f"/{T}")
def list_records(status: str | None = None, limit: int = 50):
    """TODO: return up to `limit` records, newest first. Filter by `status` when given."""
    raise HTTPException(501, "Not built yet")


@app.get(f"/{T}/{{record_id}}")
def get_record(record_id: str):
    """TODO: return one record as a dict. 404 if it does not exist."""
    raise HTTPException(501, "Not built yet")


@app.post(f"/{T}", status_code=201)
def create_record(body: dict):
    """TODO: validate the body with your Pydantic model (models.py), then insert it.

    - Make the next id yourself (for example ORD-11001) and return the new record.
    - 400 if the person or the thing it points to does not exist.
    """
    raise HTTPException(501, "Not built yet")


@app.patch(f"/{T}/{{record_id}}")
def update_status(record_id: str, body: dict):
    """TODO: change the status. 404 if missing, 422 if the status is not allowed."""
    raise HTTPException(501, "Not built yet")


@app.delete(f"/{T}/{{record_id}}", status_code=204)
def delete_record(record_id: str):
    """TODO: delete the record. 404 if missing."""
    raise HTTPException(501, "Not built yet")


# ---------- Reports: write the SQL yourself ----------

@app.get("/reports/daily")
def report_daily():
    """TODO: one row per date, oldest first: {"date", "count", "total"}.

    total = sum of the amount column (RECORDS["amount"]) over all records that day.
    """
    raise HTTPException(501, "Not built yet")


@app.get("/reports/top")
def report_top(limit: int = 5):
    """TODO: the top `limit` things (products, merchants, doctors ...):
    {"id", "name", "count", "total"}.

    Rank by REPORTS["top"]["rank_by"] ("count" or "total"), highest first; break ties by id.
    """
    raise HTTPException(501, "Not built yet")


@app.get("/reports/attention")
def report_attention():
    """TODO: records whose status is in REPORTS["attention"]["statuses"], oldest first
    (by date, then id). Pending orders, flagged transactions, no-shows and so on.
    """
    raise HTTPException(501, "Not built yet")
