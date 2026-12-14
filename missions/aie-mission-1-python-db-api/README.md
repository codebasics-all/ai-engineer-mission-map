# Mission 1 · Python app with a database and an API

**Every AI system is a software system first.** Build a small business API in Python: data in a SQL database, served through FastAPI, with three reports the business actually uses.

> Learn first: the **Mission 1** topics in your Mission Map (CS fundamentals, Python, Git, SQL, FastAPI, coding with AI tools).
> Build time: about 15 hours. No API key needed.

## The brief

Your company runs on spreadsheets. Orders, transactions or appointments live in CSV files, and every report is built by hand.
Move it to a proper app:

- the data lives in a SQL database with keys and indexes
- anyone can add, update, search and delete records through an API
- three reports come straight from SQL: activity by day, the top 5, and the records that need attention today

## Pick your domain

Set `DOMAIN` in `.env`. Pick the industry closest to the job you want. Use the same one in Missions 2 to 4 so your projects tell one story.

| Folder | Company | Tables | Reports |
|---|---|---|---|
| `data/retail/` | AtliQ Mart | customers, products, orders | Sales by day · Top products · Pending orders |
| `data/finance/` | AtliQ Bank | customers, merchants, transactions | Volume by day · Top merchants · Flagged transactions |
| `data/health/` | AtliQ Health | patients, doctors, appointments | Appointments by day · Busiest doctors · No-shows |
| `data/food/` | AtliQ Eats | customers, restaurants, orders | Orders by day · Top restaurants · Late deliveries |
| `data/mfg/` | AtliQ Hardware | technicians, machines, work_orders | Work orders by day · Machines with the most work orders · Open work orders |
| `data/hr/` | AtliQ Technologies | employees, departments, leave_requests | Leave by start date · Departments with the most leave days · Pending approvals |

Each folder has:

| File | What it is |
|---|---|
| Two small tables (for example `customers.csv`, `products.csv`) | The people and the things your records point to |
| One records table (for example `orders.csv`) | 1,000 records from Oct to Dec 2026, each with a date, an amount and a status |
| `domain.yaml` | The table names, column names, allowed statuses and report rules for this industry |

Need more data, for example to test speed? Run `python scripts/make_data.py --domain retail --rows 1000000`.

## What is done for you

| Path | What it is |
|---|---|
| `src/config.py` | Reads `DOMAIN` and `domain.yaml` |
| `src/db.py` | The SQLite connection |
| `src/load_data.py` | Loads the CSVs into SQLite, using your `schema.sql` when you write it |
| `src/main.py` | A FastAPI app with `/health` working and every other endpoint stubbed |
| `tests/` | Data checks that pass now, and API tests that pass once you build the endpoints |

## Build checklist

- [ ] Design the tables in `src/schema.sql`: types, primary keys, foreign keys and indexes
- [ ] Write the Pydantic models in `src/models.py`: a negative amount or an unknown status is rejected
- [ ] Build the CRUD endpoints in `src/main.py`: list (filter by status, newest first), get one, create, update status, delete
- [ ] Write the 3 reports in plain SQL: `/reports/daily`, `/reports/top`, `/reports/attention`
- [ ] Make every test pass: `python -m pytest -q`
- [ ] Try every endpoint by hand on the `/docs` page or in Postman
- [ ] Push to GitHub with a README a recruiter can run in 5 minutes
- [ ] Post it on LinkedIn with a 1-minute demo of the API docs page

**Stretch:** add login with an API key, paginate the list endpoint, and time the daily report on 1,000,000 rows with and without your index.

## Run it

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # set DOMAIN
python -m pytest -q           # 5 pass now; the rest pass as you build
python src/load_data.py
uvicorn main:app --reload --app-dir src
# open http://127.0.0.1:8000/docs
```

There is no UI to build in this mission. Test your endpoints on the `/docs` page FastAPI gives you, or in [Postman](https://www.postman.com/downloads/) (free): send a GET to `http://127.0.0.1:8000/health` to start, then try each endpoint. Save your requests as a Postman collection and add it to your repo, so a recruiter can try your API in one click.

## Learn just enough, in this order

1. Python for AI crash course: https://youtu.be/6GuyMZ-cSzE
2. Git and GitHub playlist (Codebasics): https://bit.ly/3SECQQ7 or Git tutorials (Corey Schafer): https://www.youtube.com/playlist?list=PL-osiE80TeTuRUfjRe54Eea17-YfnOOAx
3. SQL tutorial: https://www.youtube.com/watch?v=Rm0xH2Vpfi0 and SQLBolt for practice: https://sqlbolt.com/
4. FastAPI tutorial: https://bit.ly/497p6Ex and Pydantic docs: https://docs.pydantic.dev/
5. Spec-driven development, AI assisted coding explained: https://www.youtube.com/watch?v=mViFYTwWvcM

Use an AI coding tool, but write the SQL yourself first. Interviewers will ask you to explain every query.

## Ship, show, prove

- **Ship:** push with a README, a screenshot of the `/docs` page and the test results.
- **Show:** post on LinkedIn with a 1-minute demo and one insight from your reports.
- **Prove:** answer these out loud:
  1. Walk me through what happens when a request hits your API.
  2. Why did you pick these tables and keys?
  3. How would you make the daily report fast with a million rows?

**Resume bullet:** Built a REST API in Python, FastAPI and SQL with validated CRUD endpoints, 3 SQL reporting endpoints and 18 automated tests.

---

Part of the **Codebasics AI Engineer Mission Map**. Tag Codebasics, Dhaval Patel and Hemanand Vadivel with `#CodebasicsMissionMap` when you ship.

© 2026 Codebasics (LearnerX EdTech Pvt Ltd). For personal learning use. See LICENSE.md.
