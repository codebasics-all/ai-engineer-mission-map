"""Production wrapper: health check, prediction endpoint, request logging and metrics.
Run locally: uvicorn app.main:app --reload
"""
import logging
import os
import time
from collections import deque
from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field
from app.model import predict

logging.basicConfig(level=logging.INFO, format='{"ts":"%(asctime)s","level":"%(levelname)s","msg":%(message)s}')
log = logging.getLogger("app")
app = FastAPI(title=os.getenv("APP_NAME", "ai-service"))
STATS = {"requests": 0, "errors": 0, "llm_cost_inr": 0.0}
LATENCIES: deque[float] = deque(maxlen=1000)

@app.middleware("http")
async def track(request: Request, call_next):
    t0 = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception:
        STATS["errors"] += 1
        raise
    ms = (time.perf_counter() - t0) * 1000
    STATS["requests"] += 1
    LATENCIES.append(ms)
    if response.status_code >= 500:
        STATS["errors"] += 1
    log.info(f'{{"path":"{request.url.path}","status":{response.status_code},"ms":{ms:.1f}}}')
    return response

class In(BaseModel):
    text: str = Field(min_length=1, max_length=5000)

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/predict")
def predict_endpoint(body: In):
    out = predict(body.text)
    STATS["llm_cost_inr"] += float(out.get("cost_inr", 0))
    return out

def p95() -> float:
    if not LATENCIES:
        return 0.0
    s = sorted(LATENCIES)
    return s[int(0.95 * (len(s) - 1))]

@app.get("/metrics", response_class=PlainTextResponse)
def metrics():
    """Prometheus text format. Point Grafana or your cloud monitor at this."""
    return "\n".join([
        f"app_requests_total {STATS['requests']}",
        f"app_errors_total {STATS['errors']}",
        f"app_latency_p95_ms {p95():.1f}",
        f"app_llm_cost_inr_total {STATS['llm_cost_inr']:.2f}",
    ]) + "\n"
