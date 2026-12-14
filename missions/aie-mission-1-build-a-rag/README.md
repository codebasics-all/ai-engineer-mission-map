# Mission 1 · Build a RAG

**Chat with company documents, safely.** Build a RAG chatbot that answers with citations and respects who is allowed to see what.

> Learn first: **Phase 1: Foundations** and **Phase 2: RAG** in your Mission Map (Python, Git, how LLMs work, embeddings, vector databases, retrieval).
> Time: about 30 hours.

## The brief

Your company has hundreds of pages of policies. Staff ask the same questions all day, and finance data must never reach the wrong team.
Build a chatbot that:

- answers from the documents only, with a citation like `[01_refund_and_returns_policy.pdf p.1]`
- says **"I don't know"** when the answer is not in the documents
- never shows a document to a role that is not allowed to see it

## Pick your domain

Set `DOMAIN` in `.env`. Pick the industry closest to the job you want.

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
| `docs/*.pdf` | 10 policy documents across 5 departments |
| `roles.yaml` | 5 roles and the departments each one can see |
| `eval_questions.csv` | 60 questions: 50 answerable, 6 access-denied, 4 out of scope |

Prefer the free Codebasics RAG + RBAC challenge as your dataset and brief? It works the same way with this kit: https://bit.ly/47SttUq

## Build checklist

- [ ] Ingestion: chunk, embed and store in a vector DB (`src/ingest.py`)
- [ ] Retrieval with citations and an honest "I don't know" (`src/retrieve.py`)
- [ ] Role-based access filter on retrieval, not after it
- [ ] Chat UI in Streamlit (`src/app.py`, done for you)
- [ ] Score your chatbot on at least 20 test questions with expected answers (`python src/evaluate.py` has 50 to start from) and put the score in your README
- [ ] Post it on LinkedIn with a 2-minute demo video

**Stretch:** add hybrid search (BM25 + vectors) and a re-ranker. Show the before and after scores.

## Run it

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # add your API key and DOMAIN
pytest                        # access-control tests pass out of the box
python src/ingest.py
python src/evaluate.py
streamlit run src/app.py
```

## Learn just enough, in this order

1. RAG explained: all about retrieval augmented generation: https://youtu.be/dDkynerzV-Q
2. Agentic AI crash course, hands-on Gen AI and LangChain sections: https://youtu.be/D74el9mvNak
3. Gen AI project playlist: https://bit.ly/4ilzEnX
4. Chroma docs: https://docs.trychroma.com/
5. Codebasics RAG + RBAC challenge (dataset and brief): https://bit.ly/47SttUq

## Ship, show, prove

- **Ship:** push to your GitHub with a README, screenshots and a "How to run" section a recruiter can follow in 5 minutes.
- **Show:** post on LinkedIn (template in your Mission Map) and record a 2 to 5 minute walkthrough.
- **Prove:** answer these out loud:
  1. How did you choose chunk size and overlap?
  2. Where can access control leak data in a RAG system?
  3. A wrong answer: was it retrieval or generation? How do you tell?

**Resume bullet:** Built a citation-grounded RAG chatbot over company policy documents with role-based access control, evaluated on 60 questions.

---

Part of the **Codebasics AI Engineer Mission Map**. Tag Codebasics, Dhaval Patel and Hemanand Vadivel with `#CodebasicsMissionMap` when you ship.

© 2026 Codebasics (LearnerX EdTech Pvt Ltd). For personal learning use. See LICENSE.md.
