"""Score your agent on the labelled tickets. Run (with the mock API running):
    python src/evaluate.py --limit 100
"""
import argparse, json, os, collections
from pathlib import Path
from agent import run

DATA = Path(__file__).resolve().parents[1] / "data" / os.getenv("DOMAIN", "retail")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--limit", type=int, default=500); a = ap.parse_args()
    tickets = [json.loads(l) for l in open(DATA / "tickets_500.jsonl")][: a.limit]
    conf = collections.Counter(); correct = 0
    for t in tickets:
        pred = run(t)["action"]; conf[(t["expected_action"], pred)] += 1; correct += pred == t["expected_action"]
    n = len(tickets)
    auto = sum(v for (e, p), v in conf.items() if p != "escalate_human") / n
    should_esc = sum(v for (e, p), v in conf.items() if e == "escalate_human")
    caught = conf[("escalate_human", "escalate_human")]
    print(f"Accuracy:            {correct/n:.0%}")
    print(f"Auto-resolved:       {auto:.0%}")
    print(f"Escalations caught:  {caught}/{should_esc} ({caught/max(1,should_esc):.0%})  <- this one must be near 100%")
    for (e, p), v in sorted(conf.items()):
        if e != p: print(f"  expected {e:15s} got {p:15s} x{v}")
