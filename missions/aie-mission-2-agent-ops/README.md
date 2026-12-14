# Mission 2 · Agent Ops

**From answers to actions.** Build an agent that reads support tickets, looks up the record, checks policy and either resolves the ticket or hands it to a human.

> Learn first: **Phase 3: APIs and AI agents** in your Mission Map (FastAPI, tool calling, LangGraph, MCP, guardrails, evaluation, observability).
> Time: about 30 hours. Reuses your Mission 1 RAG for policy questions.

## The brief

Support is drowning in tickets. Most are routine: a refund inside the window, a status check, a policy question.
Some are risky: big amounts, double charges, legal threats. Your agent must clear the routine ones on its own and **never** take a risky action without a human.

Every ticket ends in exactly one action: `issue_refund`, `deny_refund`, `answer_status`, `answer_policy` or `escalate_human`.

## Pick your domain

Set `DOMAIN` in `.env`.

| Folder | Company | Industry |
|---|---|---|
| `data/retail/` | AtliQ Mart | Retail & E-commerce |
| `data/finance/` | AtliQ Bank | Banking & Finance |
| `data/health/` | AtliQ Health | Healthcare |
| `data/food/` | AtliQ Eats | Food Delivery |
| `data/mfg/` | AtliQ Hardware | Manufacturing |
| `data/hr/` | AtliQ Technologies | HR & People |

Each folder has:

| File | What it is |
|---|---|
| `tickets_500.jsonl` | 500 tickets, each labelled with the right action and the reason |
| `records.csv` | 300 records the tickets refer to |
| `customers.csv` | 120 customers with tier and city |
| `policy.json` | The rules: refund window, damage reporting hours, auto-refund limit, SLA. They match Mission 1's documents |

## What is done for you

- `mock_api/`: a working FastAPI system of record with records, policy, refunds (idempotent) and escalations
- `src/tools.py`: Python wrappers for every endpoint
- `src/evaluate.py`: scores accuracy, auto-resolve rate and how many risky tickets you caught

## Build checklist

- [ ] Agent graph in LangGraph: state, nodes, conditional edges, memory (`src/agent.py`)
- [ ] Check policy using your Mission 1 RAG chatbot (or the policy file in your domain folder)
- [ ] Expose the tools through your own MCP server (`src/mcp_server.py`)
- [ ] Human-in-the-loop when confidence is below 0.85 or the action is irreversible
- [ ] Measure: % auto-resolved and % of risky tickets correctly escalated (aim for close to 100%)

**Stretch:** split it into a multi-agent system (triage agent + resolution agent) and compare results with the single agent.
- [ ] Trace every run with LangSmith or Langfuse

## Run it

```bash
pip install -r requirements.txt
cp .env.example .env
pytest                                   # mock API tests pass out of the box
uvicorn mock_api.main:app --reload       # terminal 1
python src/evaluate.py --limit 100       # terminal 2, once your agent works
```

## Learn just enough, in this order

1. FastAPI tutorial: https://bit.ly/497p6Ex and Pydantic docs: https://docs.pydantic.dev/
2. Agentic AI crash course using LangChain: https://youtu.be/D74el9mvNak
3. What is MCP?: https://youtu.be/tzrwxLNHtRY and Build your MCP server: https://youtu.be/jLM6n4mdRuA
4. Build agents that don't break, harness engineering explained: https://youtu.be/T4Xjplt-ZKs
5. JEV explained in 17 minutes, with code: https://youtu.be/_yD790y_gq4
6. LangGraph tutorial: https://www.youtube.com/watch?v=CnXdddeZ4tQ
7. Optional: CrewAI tutorial: https://www.youtube.com/watch?v=G42J2MSKyc8

## Ship, show, prove

- **Ship:** push with a README, an architecture diagram of your graph and the evaluation numbers.
- **Show:** post on LinkedIn and record a 2 to 5 minute walkthrough of one tricky ticket.
- **Prove:** answer these out loud:
  1. Why an agent here and not a fixed workflow?
  2. How do you stop an irreversible wrong action?
  3. What does MCP give you over plain function calls?

**Resume bullet:** Built a LangGraph support agent with a custom MCP server that triaged 500 tickets, auto-resolving routine cases and escalating every high-risk one to a human.

---

Part of the **Codebasics AI Engineer Mission Map**. Tag Codebasics, Dhaval Patel and Hemanand Vadivel with `#CodebasicsMissionMap` when you ship.

© 2026 Codebasics (LearnerX EdTech Pvt Ltd). For personal learning use. See LICENSE.md.
