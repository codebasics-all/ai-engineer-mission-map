"""Route each line through the cheapest layer that is confident enough."""
import os, time
import regex_layer, ml_layer, llm_layer

ML_THRESHOLD = 0.80
COST_PER_CALL = float(os.getenv("LLM_COST_PER_1K_CALLS", 40)) / 1000

def classify(line: str) -> dict:
    t0 = time.perf_counter()
    label, conf = regex_layer.classify(line)
    layer = "regex"
    if label is None:
        label, conf = ml_layer.classify(line); layer = "ml"
        if conf < ML_THRESHOLD:
            label, conf = llm_layer.classify(line); layer = "llm"
    return {"label": label, "confidence": conf, "layer": layer,
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
            "cost_inr": COST_PER_CALL if layer == "llm" else 0.0}
