"""Build the support agent with LangGraph.

Every ticket must end in exactly one action:
  issue_refund | deny_refund | answer_status | answer_policy | escalate_human

Suggested graph:
  classify -> lookup (get_record, get_policy) -> decide -> act -> reply
                                              \-> human (if confidence < threshold or action is risky)
"""
import os
from typing import TypedDict, Literal
from dotenv import load_dotenv
load_dotenv()
THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", 0.85))
Action = Literal["issue_refund", "deny_refund", "answer_status", "answer_policy", "escalate_human"]

class State(TypedDict, total=False):
    ticket: dict
    record: dict
    policy: dict
    action: Action
    confidence: float
    reply: str

def build_graph():
    # TODO: create a StateGraph(State), add nodes and conditional edges.
    # Rules of thumb:
    # - Refunds must respect policy.json (window, damage hours, auto-refund limit).
    # - Anything irreversible above the auto-refund limit goes to a human.
    # - Legal threats, abuse and double charges always go to a human.
    # - Policy questions: call your Mission 1 RAG (or stub it first).
    raise NotImplementedError

def run(ticket: dict) -> dict:
    """Return {"action": ..., "reply": ..., "confidence": ...} for one ticket."""
    graph = build_graph()
    out = graph.invoke({"ticket": ticket})
    return {"action": out["action"], "reply": out.get("reply", ""), "confidence": out.get("confidence", 1.0)}
