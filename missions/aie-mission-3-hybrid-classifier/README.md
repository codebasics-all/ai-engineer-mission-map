# Mission 3 · Hybrid Classifier

**Regex + ML + LLM, used wisely.** Calling an LLM for every log line costs a fortune. Build a classifier that uses the cheapest tool that is good enough for each line.

> Learn first: **Phase 4: Machine learning that still matters** in your Mission Map (Pandas, SQL, just-enough statistics, the ML workflow, evaluation).
> Time: about 30 hours.

## The brief

Your company's systems produce millions of log lines and support notes a day. Classify each one into one of 7 labels:
`payment_failure`, `auth_failure`, `timeout`, `capacity_issue`, `data_sync_error`, `security_alert`, `info`.

| Layer | Handles | Cost |
|---|---|---|
| Regex | Structured lines with clear codes (about 60%) | Free, instant |
| ML model | Free-form service messages (about 35%) | Cheap, fast |
| LLM | Rare, messy human notes (about 5%) | Slow, costly |

Goal: cut LLM calls by 80% or more without losing accuracy.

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

Each folder has `logs_10000.csv` (10,000 labelled lines) and `rare_cases_500.csv` (500 messy, hard cases).
Need the full 100,000 lines? Run `python scripts/make_logs.py --domain retail --rows 100000`.

## Build checklist

- [ ] Explore the data; split train and test; cross-validate
- [ ] Regex layer for the obvious (`src/regex_layer.py`, 2 rules given)
- [ ] ML layer: TF-IDF + logistic regression first, then sentence-transformers (`src/ml_layer.py`)
- [ ] LLM fallback for low-confidence lines (`src/llm_layer.py`)
- [ ] Compare accuracy, cost per 1,000 lines and latency per layer (`python src/evaluate.py`)
- [ ] Serve it with FastAPI (`src/api.py`, done for you)
- [ ] Track experiments in MLflow

**Stretch:** use DBSCAN on embeddings to discover new log types the labels missed.

## Run it

```bash
pip install -r requirements.txt
cp .env.example .env
pytest                          # data and regex tests pass out of the box
python src/ml_layer.py          # after you implement train()
python src/evaluate.py --limit 2000
python src/evaluate.py --file rare_cases_500.csv --limit 500
```

## Learn just enough, in this order

1. Log classification project (Codebasics): https://bit.ly/4hu5EoL
2. Machine learning full course for beginners: https://youtu.be/SkvBO4ROl3Q
3. Feature engineering playlist: https://bit.ly/3IFa3Yf
4. MLflow tutorial: https://www.youtube.com/watch?v=6ngxBkx05Fs

## Ship, show, prove

- **Ship:** push with the evaluation table (accuracy, cost and latency per layer) in your README.
- **Show:** post the "cost if everything went to the LLM" vs your cost. That number gets attention.
- **Prove:** answer these out loud:
  1. Is statistical ML dead in the Gen AI era? Defend your answer with this project.
  2. Precision or recall: which mattered more here, and why?
  3. How did you decide which lines go to the LLM?

**Resume bullet:** Designed a hybrid regex + ML + LLM log classifier that cut LLM calls by over 80% at the same accuracy; served via FastAPI and tracked in MLflow.

---

Part of the **Codebasics AI Engineer Mission Map**. Tag Codebasics, Dhaval Patel and Hemanand Vadivel with `#CodebasicsMissionMap` when you ship.

© 2026 Codebasics (LearnerX EdTech Pvt Ltd). For personal learning use. See LICENSE.md.
