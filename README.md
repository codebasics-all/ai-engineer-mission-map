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
| `missions/` | The 4 mission kits: brief, starter code, data for 6 industries, tests |
| `content/mission-map.json` | Everything on the page the team updates monthly: learning blocks, links, hours, missions |
| `data/job-pulse.json` | What the latest ~1,000 AI engineer jobs ask for, refreshed every Monday |
| `data/ai-engineer-jobs.csv` | The job list behind the pulse: title, company, location, source, date, link, skills |
| `skills/` | Free Claude skills: an AI tutor for this map, and interview practice on your missions |
| `scripts/jobs_pulse.py` | The weekly job scan |

## The 4 missions

| # | Mission | Kit |
|---|---|---|
| 1 | Build a RAG: chat with company documents, safely | [missions/aie-mission-1-build-a-rag](missions/aie-mission-1-build-a-rag) |
| 2 | Agent Ops: from answers to actions | [missions/aie-mission-2-agent-ops](missions/aie-mission-2-agent-ops) |
| 3 | Hybrid Classifier: regex + ML + LLM, used wisely | [missions/aie-mission-3-hybrid-classifier](missions/aie-mission-3-hybrid-classifier) |
| 4 | Ship It: live, monitored, secure, on the cloud | [missions/aie-mission-4-ship-it](missions/aie-mission-4-ship-it) |

## For the Codebasics team

### Monthly content update
Edit `content/mission-map.json`, raise `version` (format `YYYY.MM.DD`) and set `updated` (for example `5 Jan 2027`). Every page that taps Update gets it. You can change links, hours, focus and skim topics, add a learning block (`id`, `name`, `gate` 1 to 5, `hours`, `links`), hide one (`"hidden": true`), or swap a mission's content by its `code`.

### Weekly job pulse
`.github/workflows/jobs-pulse.yml` runs every Monday. It runs 6 Apify scrapers (LinkedIn India and US, Naukri, Indeed India and US, Glassdoor US), about 1,000 posts, counts how many mention each skill, and commits `data/job-pulse.json` and `data/ai-engineer-jobs.csv`.

- One-time setup: add a repo secret `APIFY_TOKEN` (Settings → Secrets and variables → Actions).
- Cost: about $0.40 per 1,000 jobs on Apify, so under $2 a month.
- Run it now: Actions → Weekly AI engineer job pulse → Run workflow.
- Job descriptions are only read to count skills. They are never stored here. Each row links back to the original post.

### Public access
The page reads this repo through `raw.githubusercontent.com`, which only works for a **public** repo. Keep it public (or move it to the public Codebasics org) before sharing the page.
