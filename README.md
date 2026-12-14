# AI Engineer Mission Map (Codebasics)

Your week-by-week mission map to become a job-ready AI engineer, with free resources.

**Learn → Do → Show → Approach.** Learn just enough, build 4 real projects, show your work, then approach jobs with proof.

## Start here

1. Download [`download/AI Engineer Mission Map.html`](download/) and the Excel tracker next to it.
2. Open the HTML in any browser. It works offline. You see the full week-by-week map straight away.
3. Tap **Customize my map** if you want it fitted to you: where you start, what you already know, hours per week, your industry.
4. Tap **Update from GitHub** any time you are online. It pulls this month's map and this week's job pulse from this repo. Offline, you keep the version built into the file.
5. Tick tasks as you go. Connect the Excel tracker (Chrome or Edge) and every tick saves into it.

No job guarantee. This map builds real skills and proof of work.

## What is in this repo

| Folder | What it holds |
|---|---|
| `download/` | The offline page and the starter Excel tracker |
| `missions/` | The 5 mission kits: brief, starter code, data for 6 industries, tests |
| `content/mission-map.yaml` | Everything in the mission map, built from Dhaval's AI Engineer Roadmap 2027, in one file the team edits: learning blocks, video chapters, missions, cohort box |
| `content/mission-map.json` | Built automatically from the YAML. The page reads this |
| `data/job-pulse.json` | Tech and core skills the latest 1,000 AI engineer jobs ask for, refreshed every Monday |
| `data/ai-engineer-jobs.csv` | The job list behind the pulse: title, company, location, source, date, link, skills |
| `skills/` | Free Claude skills: an AI tutor for this map, and interview practice on your missions |
| `scripts/jobs_pulse.py` | The weekly job scan |

## The 6 missions

| # | Mission | Kit |
|---|---|---|
| 1 | Python app with a database and an API | [missions/aie-mission-1-python-db-api](missions/aie-mission-1-python-db-api) |
| 2 | Build a RAG: chat with company documents, safely | [missions/aie-mission-2-build-a-rag](missions/aie-mission-2-build-a-rag) |
| 3 | Agent Ops: from answers to actions | [missions/aie-mission-3-agent-ops](missions/aie-mission-3-agent-ops) |
| 4 | Hybrid Classifier: regex + ML + LLM, used wisely | [missions/aie-mission-4-hybrid-classifier](missions/aie-mission-4-hybrid-classifier) |
| 5 | Ship It: live, monitored, secure, on the cloud | [missions/aie-mission-5-ship-it](missions/aie-mission-5-ship-it) |
| 6 | Get hired: interviews and the job hunt | Uses your Missions 1 to 5, plus the [interview practice skill](skills/interview-practice) |

## For the Codebasics team

### Content updates (Dhaval and the team)
Edit `content/mission-map.yaml` on GitHub and commit. A GitHub job checks it and publishes `content/mission-map.json` within a minute. Step-by-step guide: [`content/HOW-TO-EDIT.md`](content/HOW-TO-EDIT.md). Readable review copy: [`content/CONTENT-PACK.md`](content/CONTENT-PACK.md).

### Weekly job pulse
`.github/workflows/jobs-pulse.yml` runs every Monday. It runs Apify scrapers for LinkedIn (India, US, UK, Germany, Canada, Singapore, UAE, Australia), Naukri, Indeed (India, US, UK) and Glassdoor (US), about 1,300 posts across 8 countries, keeps the latest 1,000, counts how many mention each tech and core skill, and commits `data/job-pulse.json` and `data/ai-engineer-jobs.csv`.

- One-time setup: add a repo secret `APIFY_TOKEN` (Settings → Secrets and variables → Actions).
- Cost: about $0.60 a week on Apify (13 small runs), under $3 a month. Each run is capped at $1.
- Run it now: Actions → Weekly AI engineer job pulse → Run workflow.
- Job descriptions are only read to count skills. They are never stored here. Each row links back to the original post.

### Public access
The page reads this repo through `raw.githubusercontent.com`, which only works for a **public** repo. Keep it public (or move it to the public Codebasics org) before sharing the page.

## For the team
- Edit content: `content/mission-map.yaml` (see `content/HOW-TO-EDIT.md`).
- Page code: `page/` (build with `cd page && npm install && cd .. && python page/build.py`; the Build Action does this for you).
- Change log for Dhaval: `docs/Mission Map changes.html` (source `docs/changes.py`).
- Prompt to continue this work with Claude: `docs/PROMPT-FOR-CLAUDE.md`.
