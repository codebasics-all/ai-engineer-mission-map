"""Mission Map changes log for Dhaval.

Add new entries at the top of CHANGES (newest batch first), then run from the repo root:
    python docs/changes.py
It writes docs/Mission Map changes.html (light theme). Status values: "Needs Dhaval's OK", "Done", "Question".
Status values: "Needs Dhaval's OK", "Done", "Question".
"""
import html, sys, os, datetime

DOC = "AI Engineer Roadmap 2027.docx"

CHANGES = [
  {"date": "14 Dec 2026", "title": "Six missions: new Mission 1 kit, kits renumbered", "items": [
    dict(area="Missions", what="New kit missions/aie-mission-1-python-db-api: a Python, SQL and FastAPI app for all 6 industries (customers, products and orders for AtliQ Mart; patients, doctors and appointments for AtliQ Health; and so on). 1,000 records per industry, three SQL reports, starter code and 18 tests (5 pass out of the box, the rest pass as the learner builds).",
         why="Dhaval's mission map starts with a Python app with a database and an API before RAG.", source="Dhaval", where="missions/", status="Done"),
    dict(area="Missions", what="Kit folders renumbered to match: aie-mission-2-build-a-rag, aie-mission-3-agent-ops, aie-mission-4-hybrid-classifier, aie-mission-5-ship-it. Mission numbers inside READMEs, code comments and ticket data updated. Phase references replaced with mission references. Gen AI project playlist removed from the RAG kit (outdated).",
         why="So a learner on Mission 2 lands on a kit called Mission 2.", source="Dhaval", where="missions/, README.md, content/mission-map.yaml repo fields", status="Done"),
  ]},
  {"date": "14 Dec 2026", "title": "Customize: see the time change as you pick", "items": [
    dict(area="Customize", what="The plan summary (weeks, hours, finish date) now stays pinned at the bottom of Customize with the Show my map button, flashes when it changes, and shows the split: learning, missions and DSA hours, plus how many hours you skip because you already know them. Each skill you rate shows how many hours it saves.",
         why="Hem: the number did not seem to update while choosing. It was updating, but it sat below the fold and single choices often moved it by only a few hours.", source="Hem", where="Customize", status="Done"),
  ]},
  {"date": "14 Dec 2026", "title": "Job pulse now uses Dhaval's method, in 8 countries", "items": [
    dict(area="Job pulse", what="Same 4 search terms as Dhaval's Naukri runs (AI Engineer, LLM Engineer, Generative AI Engineer, Agentic AI Engineer), now on LinkedIn in 8 countries plus Naukri, Indeed and Glassdoor. Dhaval's two Naukri exports from 13 Dec are included as India data.",
         why="Hem: use Dhaval's dump and search terms, but keep our 8 countries.", source="Hem; Dhaval's Naukri analysis", where="Job pulse", status="Needs Dhaval's OK"),
    dict(area="Job pulse", what="Same cleaning as Dhaval's file: one row per job link, one row per job title and company, AI, GenAI, LLM and agentic engineer or developer titles only (prompt engineers, MLOps, LLM model trainers, full stack and security roles left out). Our rules keep 745 of the 749 jobs they select from his exports in the same window. We also keep only posts from the last 45 days, so it stays a weekly pulse.",
         why="Match Dhaval's numbers.", source="Dhaval's ai_engineer_jobs_clean.csv", where="Job pulse", status="Needs Dhaval's OK"),
    dict(area="Job pulse", what="Skills now count only when the job requires them. Text under nice to have, good to have, preferred or bonus, and sentences like 'X is a plus', are not counted. Checked on Dhaval's jobs: our required-to-mentioned ratios match his (for example LLMs 0.91 vs 0.90, machine learning 0.90 vs 0.90). The pulse also has the numbers by experience (0-2, 3-5, 6+ years).",
         why="The old method counted any mention, so machine learning looked like 62%. Required is the honest number.", source="Dhaval's required-in-description method", where="Job pulse headline now says what jobs require", status="Needs Dhaval's OK"),
  ]},
  {"date": "14 Dec 2026", "title": "Edit the tracker on the page", "items": [
    dict(area="Cohort", what="Join the waitlist button now goes to the waitlist page: codebasics.io/waitlist/ai-engineering-bootcamp-software-engineers (was the bootcamp page).",
         why="Hem's link.", source="Hem", where="Cohort box", status="Done"),
    dict(area="Tracker", what="The page is now where learners edit everything; the Excel file is where it is saved. My tracker is always visible (saved in the browser until Excel is connected). Learners can set a block's status (Not started, In progress, Done), open a block to tick single tasks, change the date a task was done, and see all tasks in a new Tasks tab (To do, Done, All). Every change saves to Excel when it is connected.",
         why="Hem: edit status and progress in the HTML itself, and use the tracker as the place the data is saved.", source="Hem", where="Track your progress (was Track it in Excel)", status="Done"),
    dict(area="Tracker", what="Fixed: optional blocks (like CS fundamentals for software engineers) no longer count against a phase's progress.", why="Phase 1 could never reach 100% for software engineers.", source="Testing", where="Tracker progress", status="Done"),
  ]},
  {"date": "14 Dec 2026", "title": "Tracker table on the page", "items": [
    dict(area="Tracker", what="Once the Excel tracker is connected, a My tracker bar appears under it (progress, tasks done, done this week). Tap it to open the same tables as the Excel file: Dashboard (4 tiles, block progress, next up), Plan (dates, hours, status) and Weekly (planned vs done, gap, this week highlighted). Updates live with every tick.",
         why="Hem: show the tracker table on the page, like the Excel sheet, behind a dropdown.", source="Hem", where="Track it in Excel", status="Done"),
  ]},
  {"date": "14 Dec 2026", "title": "Skill picker, Sync button, tutorial box", "items": [
    dict(area="Customize", what="Skill levels are now picked directly: None, Basic, Intermediate or Expert for each skill, in one tap. Before, you tapped a skill up to 3 times to reach Expert.",
         why="Hem: one tap to the level you mean.", source="Hem", where="Customize, question 3", status="Done"),
    dict(area="Hero", what="The button now says Sync with GitHub (was Update from GitHub).", why="Hem's wording.", source="Hem", where="Top of the page", status="Done"),
    dict(area="Help", what="Get help section now says Use these AI skills, or watch the tutorial, and has a How to use this mission map video box. It shows Video coming soon until we add the video; then the chapters appear with clickable timestamps.",
         why="Hem: a tutorial from the mission map YouTube video we will record.", source="Hem", where="Stuck? Get help", status="Needs Dhaval's OK"),
  ]},
  {"date": "14 Dec 2026", "title": "Customize logic check and Software engineer role", "items": [
    dict(area="Customize", what="Developer is now called Software engineer. Software engineers and data professionals both skim Phases 1 and 4 (before, data professionals were told this but nothing was skimmed).",
         why="Hem: Software engineer is the role people search for. The data professional skim was a bug.", source="Hem; logic review", where="Customize, question 1", status="Done"),
    dict(area="Customize", what="Fixed: setting DSA to intermediate used to cut the AI system design and DSA interviews block from 8 h to 2 h. DSA level now changes only the weekly DSA practice (basic 75%, intermediate half, expert none).",
         why="Most of that block is AI system design, which DSA skill does not cover.", source="Logic review", where="Customize, question 3", status="Done"),
    dict(area="Customize", what="Weekly DSA can take at most 20% of your weekly hours. The target buttons now show the real DSA hours for your level and hours.",
         why="At 5 h a week, DSA took 40% of the time and stretched the map to 68 weeks.", source="Logic review", where="Customize, question 2", status="Done"),
    dict(area="Customize", what="Skill list updated for the new map: new CS fundamentals chip; Math and statistics is now Pandas and statistics (drives Phase 4 data block); Using AI tools daily is now AI coding tools (drives the Claude Code and Cursor block); SQL now drives the Phase 1 SQL block.",
         why="Two chips changed nothing, and the new blocks had no chip.", source="Logic review", where="Customize, question 3", status="Done"),
    dict(area="Go deeper", what="Freshers vs experienced table now has 3 rows: student or fresher, software engineer, data analyst or scientist.",
         why="Matches the roles in Customize and the new DSA and CS fundamentals advice.", source="Hem", where="Go deeper", status="Needs Dhaval's OK"),
  ]},
  {"date": "14 Dec 2026", "title": "Look and words: more space, less text", "items": [
    dict(area="Design", what="More space between sections, softer cards, quieter week rows (hours and Resources on one line, no repeated Learn and Do tags, phase names as small labels). Learn, Do, Show and Approach each have their own colour.",
         why="Hem: the page felt congested. Aim for an Apple-like page: easy to read, less clutter.", source="Hem", where="Whole page", status="Done"),
    dict(area="Words", what="Shorter text everywhere. The Learn, Do, Show and Approach panels now have 3 or 4 short points each, with new headlines: Only what the job needs. Build what companies build. The real game is showing. Network early, reach out with proof.",
         why="Less to read before people start.", source="Hem", where="Hero panels, job pulse, map header", status="Needs Dhaval's OK"),
    dict(area="Phase 0", what="First task renamed from Before you start: fit and study slot to Is AI engineering for you? Pick your weekly study slot.",
         why="It sat under a Before you start label, so the old name repeated it.", source="Design review", where="Week 1", status="Done"),
  ]},
  {"date": "14 Dec 2026", "title": "Approach: LinkedIn, networking, cold email, mentoring", "items": [
    dict(area="Approach", what="New task in week 1: LinkedIn profile checklist (photo, headline, About, Open to work, top 5 skills from the job pulse, Featured projects, custom URL, follow 10 AI engineers).",
         why="The 2026 version of the doc had a LinkedIn checklist link; the 2027 doc does not. Learners should set up the shop on day 1.",
         source="Hem; Dhaval's 2026 doc (Codebasics LinkedIn and ATS checklists)", where="Week 1, Approach", status="Needs Dhaval's OK"),
    dict(area="Approach", what="New task in week 1: Build your network from week 1. Start a referral pool of 5 to 10 learners who agree to refer each other later, connect with 5 people a week with a personal note, give before you ask, keep a network tracker, go to meetups.",
         why="Most jobs come through people, and you cannot build a network in the week you need it.",
         source="Hem; freeCodeCamp and Cisco networking guides", where="Week 1, Approach, then a weekly habit", status="Needs Dhaval's OK"),
    dict(area="Approach", what="Phase 6 outreach now teaches cold email: find the hiring manager and their email, a 4-line email (who you are, why this company, one project link, a small ask), a specific subject line, one follow-up after 5 to 7 days. Plus cold LinkedIn messages, cold calls and asking your referral pool. Links to Hunter, CNBC and Workable templates.",
         why="Hem asked for cold email to be taught, not just mentioned.", source="Hem", where="Phase 6: Cold emails, cold messages, cold calls and referrals", status="Needs Dhaval's OK"),
    dict(area="Core skills", what="New Phase 6 task: Mentoring and leadership. Answer 10 questions a week on Discord, run one study session, teach what you build, find your own mentor. Links: The Pragmatic Engineer, daily.dev mentorship guide, StaffEng.",
         why="Mentoring and leadership shows up in the job pulse core skills; it was the only core skill not covered in the map.",
         source="Hem; weekly job pulse", where="Phase 6, and the job pulse now links to it", status="Needs Dhaval's OK"),
  ]},
  {"date": "14 Dec 2026", "title": "Gaps found by comparing with other YouTubers' 2027 roadmaps", "items": [
    dict(area="DSA", what="New Customize question: Which companies are you targeting? Big product companies add 4 h of DSA a week, Both adds 2 h (the default), AI-first startups add none. One pattern per week (arrays, hashing, two pointers, ... DP, mixed). About 150 pattern problems in total. Links: Codebasics DSA playlist, LeetCode Top Interview 150.",
         why="Harry's video (DSA vs AI in 2027): DSA is still the first filter at big product companies. Love Babbar and Apna College say the same. Our map had no DSA at all.",
         source="CodeWithHarry RfoCuO3-wlM; Love Babbar; Apna College", where="Customize, and a weekly DSA task in every week card", status="Needs Dhaval's OK"),
    dict(area="Phase 1", what="New block: CS fundamentals (OOP, databases, operating systems, networking), 6 h. Only in the plan for students, freshers, non-tech and career-break learners; developers and data professionals see it in Go deeper.",
         why="Harry: companies now pay engineers to debug and scale AI-written code, which needs the basics. Product-company interviews still ask them.",
         source="CodeWithHarry", where="Phase 1", status="Needs Dhaval's OK"),
    dict(area="Phase 1", what="New block: Coding with AI agents (Claude Code and Cursor), 3 h, using our own crash course videos with watch/skip chapters. Plan first, small steps, review every diff, rules files, never ship code you cannot explain.",
         why="Every 2027 roadmap we checked treats AI coding tools as a basic skill.", source="CampusX; CodeWithHarry; Codebasics videos HpnISrNvo0U and 5tvsM6l7TiU",
         where="Phase 1", status="Needs Dhaval's OK"),
    dict(area="Phase 1", what="SQL moved from Phase 4 into Phase 1 (new 3 h block: SQL and a database for your app). Phase 4 data block is now Pandas and statistics, 4 h instead of 6.",
         why="Harry lists a solid backend with a database as one of the four AI engineer skills. Learners need SQL before the RAG and agent projects, not after.",
         source="CodeWithHarry; job pulse", where="Phase 1 and Phase 4", status="Needs Dhaval's OK"),
    dict(area="Phase 2", what="New block: Advanced RAG (hybrid search, re-ranking, SQL RAG, graph RAG), 4 h. Mission 1 stretch goal changed from hybrid search to SQL or graph RAG, since hybrid search is now core.",
         why="RAG is in 55% of job posts. Basic RAG breaks on real company data.", source="CampusX; Maddy Zhang (Google AI engineer); job pulse; our AtliQ hybrid RAG video",
         where="Phase 2 and Mission 1", status="Needs Dhaval's OK"),
    dict(area="Phase 5", what="Evaluation, latency and cost optimization is now a core block in Phase 5 (3 h): accuracy, p95 latency, cost per request, caching, routing to small models, fallbacks. It was inside the optional Advanced section.",
         why="Harry calls this the biggest differentiator. Evaluation appears in 60% of job posts.", source="CodeWithHarry; job pulse", where="Phase 5", status="Needs Dhaval's OK"),
    dict(area="Phase 5", what="AI security moved from Advanced (optional) into core Phase 5, now called AI security and red-teaming.",
         why="Prompt injection and leaky agents are now standard interview topics.", source="Gap review", where="Phase 5", status="Needs Dhaval's OK"),
    dict(area="Advanced", what="Context engineering block trimmed to context and harness design only (cost moved to Phase 5).", why="Avoid repeating Phase 5.", source="Follows from the change above", where="Advanced (optional)", status="Needs Dhaval's OK"),
    dict(area="Missions", what="Every mission's interview list now ends with: How would you serve this to 10,000 users at the same time? Walk through caching, queues, rate limits, autoscaling and cost.",
         why="Harry: the scaling question is now asked in almost every AI engineer interview.", source="CodeWithHarry", where="All 4 missions, Interview questions", status="Needs Dhaval's OK"),
    dict(area="Hours", what="Core map is now 116 hours (was 89) plus the weekly DSA. The default map (fresher, 20 h a week, both doors open) is 13 weeks. A developer who skips what they know gets about 10 weeks.",
         why="Result of the additions above.", source="", where="Your N-week map", status="Question"),
  ]},
  {"date": "13 to 14 Dec 2026", "title": "Earlier additions that are not in Dhaval's doc", "items": [
    dict(area="Job pulse", what="Weekly job pulse: the latest 1,000 AI engineer job posts from LinkedIn, Naukri, Indeed and Glassdoor across 8 countries, split into tech skills and core skills, with India, US and Rest of world tabs. Each skill links to the week where you learn it.",
         why="Shows learners the map follows the market. Note: it counts how often a skill is mentioned in a post, not whether it is marked required, so numbers will differ from the Naukri 'required' method in the doc.",
         source="Hem; Apify scan every Monday via GitHub Actions", where="Section below the hero", status="Needs Dhaval's OK"),
    dict(area="Career Shorts", what="A shelf of 10 Codebasics career guidance Shorts with thumbnails. A Claude task updates the list every Monday.",
         why="Hem's request.", source="Hem", where="Career guidance in 60 seconds", status="Done"),
    dict(area="Videos", what="After Customize, long videos show which chapters to watch and which to skip, based on the learner's skill levels.",
         why="Hem's request: do not make experienced people sit through basics.", source="Hem", where="Free resources in each task", status="Done"),
    dict(area="Cohort", what="Box for the live AI Engineering cohort waitlist, and the AI in 30 Days link fixed.", why="Hem's request.", source="Hem", where="Below the map", status="Done"),
    dict(area="Mission kits", what="Kit tweaks: Mission 1 adds scoring on at least 20 test questions, a LinkedIn post item, and the RAG plus RBAC challenge as an alternative dataset. Mission 2 checks policy using the Mission 1 chatbot and traces every run with LangSmith or Langfuse. Mission 3 adds MLflow. Mission 4 deploys the Phase 3 agent.",
         why="Match the builds in Dhaval's doc and what job posts ask for.", source="Dhaval's doc; job pulse", where="GitHub mission kits", status="Needs Dhaval's OK"),
    dict(area="Phase 3", what="The LangGraph tutorial is only in Mission 2's resources. Suggest also adding it to the Phase 3 agents block.", why="Agents are in 62% of job posts.", source="Gap review", where="Phase 3", status="Question"),
    dict(area="Word doc", what="Mission kit links (GitHub) added to the 2027 Word doc before Phases 3, 4, 5 and Advanced, plus a repo link under How to use it.", why="Hem's request.", source="Hem", where=DOC, status="Done"),
    dict(area="Editing", what="All page content lives in one file, content/mission-map.yaml on GitHub. Edit it in the browser and commit; the page updates for everyone who taps Update. HOW-TO-EDIT.md explains each field.",
         why="So Dhaval can change resources and hours without a developer.", source="Hem", where="GitHub repo", status="Done"),
  ]},
]

QUESTIONS = [
  "When do we record the how-to-use mission map video for the tutorial box?",
  "Are you OK with 4 h of DSA a week for big product companies, and 2 h as the default?",
  "Should CS fundamentals be for students and freshers only, or for everyone?",
  "Do we keep 116 core hours (13 weeks at 20 h a week), or trim somewhere?",
  "Should the LangGraph tutorial move into Phase 3?",
  "Which Codebasics videos should replace the outside links for cold email, networking and mentoring, if we have them?",
  "Do you want these changes added to the Word doc too?",
]

CSS = """
body{font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f6f8fb;color:#1b2433;margin:0;line-height:1.55}
.w{max-width:980px;margin:0 auto;padding:32px 20px 60px}
h1{font-size:30px;margin:0 0 6px}h2{font-size:20px;margin:34px 0 10px}
.lede{color:#4a5568;margin:0 0 18px}
.sum{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 6px}
.chip{background:#fff;border:1px solid #dfe5ee;border-radius:999px;padding:6px 12px;font-size:14px}
.chip b{color:#2563eb}
.batch{background:#fff;border:1px solid #e3e8f0;border-radius:14px;margin:16px 0;overflow:hidden}
.bh{padding:14px 18px;border-bottom:1px solid #eef1f6;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.bh h3{margin:0;font-size:17px}.bh .d{color:#718096;font-size:14px}
.it{padding:14px 18px;border-bottom:1px solid #f0f3f8;display:grid;grid-template-columns:120px 1fr;gap:6px 16px}
.it:last-child{border-bottom:0}
.ar{font-weight:700;font-size:13px;color:#2563eb;text-transform:uppercase;letter-spacing:.03em}
.wh{font-weight:600}.mt{font-size:14px;color:#4a5568}.mt b{color:#1b2433}
.st{display:inline-block;font-size:12px;font-weight:700;border-radius:6px;padding:2px 8px;margin-top:6px}
.s-ok{background:#fff4e5;color:#b45309}.s-done{background:#e7f8ef;color:#15803d}.s-q{background:#eef2ff;color:#4338ca}
ol{background:#fff;border:1px solid #e3e8f0;border-radius:14px;padding:16px 16px 16px 40px}ol li{margin:6px 0}
.ft{color:#718096;font-size:13px;margin-top:30px}
@media(max-width:640px){.it{grid-template-columns:1fr}}
@media print{body{background:#fff}.batch,ol{break-inside:avoid}}
"""

def e(x): return html.escape(str(x))

def build(out):
    n = sum(len(b["items"]) for b in CHANGES)
    need = sum(1 for b in CHANGES for i in b["items"] if i["status"] == "Needs Dhaval's OK")
    q = sum(1 for b in CHANGES for i in b["items"] if i["status"] == "Question")
    cls = {"Needs Dhaval's OK": "s-ok", "Done": "s-done", "Question": "s-q"}
    h = [f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Mission Map changes for Dhaval</title><style>{CSS}</style></head><body><div class='w'>",
         "<h1>AI Engineer Mission Map: changes for Dhaval</h1>",
         f"<p class='lede'>Everything in the Mission Map that differs from your Word doc, <i>{e(DOC)}</i>, with why we changed it and where it came from. Newest first. This page is updated with every change.</p>",
         f"<div class='sum'><span class='chip'><b>{n}</b> changes</span><span class='chip'><b>{need}</b> need your OK</span><span class='chip'><b>{q}</b> open questions</span><span class='chip'>Updated {e(datetime.date.today().strftime('%d %b %Y'))}</span></div>",
         "<h2>Questions for our call</h2><ol>" + "".join(f"<li>{e(x)}</li>" for x in QUESTIONS) + "</ol>",
         "<h2>All changes</h2>"]
    for b in CHANGES:
        h.append(f"<section class='batch'><div class='bh'><h3>{e(b['title'])}</h3><span class='d'>{e(b['date'])}</span></div>")
        for i in b["items"]:
            meta = f"<b>Why:</b> {e(i['why'])}"
            if i.get("source"): meta += f"<br><b>Source:</b> {e(i['source'])}"
            meta += f"<br><b>Where:</b> {e(i['where'])}"
            h.append(f"<div class='it'><div class='ar'>{e(i['area'])}</div><div><div class='wh'>{e(i['what'])}</div><div class='mt'>{meta}</div><span class='st {cls.get(i['status'],'s-q')}'>{e(i['status'])}</span></div></div>")
        h.append("</section>")
    h.append("<p class='ft'>Source of this page: docs/changes.py in the GitHub repo. Content edits go in content/mission-map.yaml on GitHub (codebasics-all/ai-engineer-mission-map).</p></div></body></html>")
    open(out, "w").write("".join(h))
    print(f"{n} changes, {need} need OK, {q} questions ->", out)

if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "Mission Map changes.html"))
