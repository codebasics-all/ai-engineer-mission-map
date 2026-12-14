"""Compare layers on accuracy, cost and latency. Run: python src/evaluate.py --file logs_10000.csv --limit 2000"""
import argparse, os
from pathlib import Path
import pandas as pd
from pipeline import classify

DATA = Path(__file__).resolve().parents[1] / "data" / os.getenv("DOMAIN", "retail")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--file", default="logs_10000.csv"); ap.add_argument("--limit", type=int, default=2000)
    a = ap.parse_args()
    df = pd.read_csv(DATA / a.file).head(a.limit)
    res = pd.DataFrame([classify(x) for x in df.line]); res["correct"] = res.label.values == df.label.values
    summary = res.groupby("layer").agg(lines=("label", "size"), accuracy=("correct", "mean"), avg_ms=("latency_ms", "mean"), cost_inr=("cost_inr", "sum"))
    summary["share"] = summary.lines / len(res)
    print(summary.round(3))
    print(f"\nOverall accuracy {res.correct.mean():.1%} | LLM calls {int((res.layer=='llm').sum())} of {len(res)} | cost Rs {res.cost_inr.sum():.2f}")
    print(f"Cost if every line went to the LLM: Rs {len(res) * float(os.getenv('LLM_COST_PER_1K_CALLS', 40)) / 1000:.2f}")
