"""Weekly AI engineer job pulse for the Mission Map.

Runs 6 Apify job scrapers (LinkedIn India + US, Naukri, Indeed India + US, Glassdoor US),
about 1,000 job posts in total, then writes two small files the Mission Map page reads:

  data/job-pulse.json       skill shares (all, India, US), counts, date
  data/ai-engineer-jobs.csv one row per job: title, company, location, region, source, date, link, skills

Full job descriptions are only read to find skills. They are never stored in this repo.

Needs the APIFY_TOKEN environment variable (a GitHub Actions secret). Cost is about $0.40 per 1,000 jobs.
Usage:
  python scripts/jobs_pulse.py                 # scrape fresh and write data/
  python scripts/jobs_pulse.py --datasets a,b  # reuse existing Apify dataset ids, same order as SOURCES
"""
import json, re, csv, os, sys, datetime, html, urllib.request, urllib.parse

TOKEN = os.environ.get("APIFY_TOKEN", "")
API = "https://api.apify.com/v2"
KEYWORDS = os.environ.get("JOB_KEYWORDS", "AI Engineer")
SOURCES = [  # (source, country, actor, input). About 1,300 posts so ~1,000 stay after cleaning.
    ("LinkedIn", "India", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "India", "datePosted": "r2592000", "limit": 175}),
    ("LinkedIn", "United States", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "United States", "datePosted": "r2592000", "limit": 175}),
    ("LinkedIn", "United Kingdom", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "United Kingdom", "datePosted": "r2592000", "limit": 150}),
    ("LinkedIn", "Germany", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "Germany", "datePosted": "r2592000", "limit": 75}),
    ("LinkedIn", "Canada", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "Canada", "datePosted": "r2592000", "limit": 75}),
    ("LinkedIn", "Singapore", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "Singapore", "datePosted": "r2592000", "limit": 50}),
    ("LinkedIn", "UAE", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "United Arab Emirates", "datePosted": "r2592000", "limit": 50}),
    ("LinkedIn", "Australia", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "Australia", "datePosted": "r2592000", "limit": 50}),
    ("Naukri", "India", "valig~naukri-jobs-scraper", {"keywords": KEYWORDS, "jobAge": "30", "sort": "f", "limit": 200}),
    ("Indeed", "India", "valig~indeed-jobs-scraper", {"title": KEYWORDS, "country": "in", "datePosted": "14", "limit": 100}),
    ("Indeed", "United States", "valig~indeed-jobs-scraper", {"title": KEYWORDS, "country": "us", "datePosted": "14", "limit": 150}),
    ("Glassdoor", "United States", "valig~glassdoor-jobs-scraper", {"keywords": KEYWORDS, "location": "United States", "daysOld": 30, "sortBy": "date_desc", "limit": 100}),
]
OLD_ORDER = [("LinkedIn", "India"), ("LinkedIn", "United States"), ("Naukri", "India"), ("Indeed", "India"), ("Indeed", "United States"), ("Glassdoor", "United States")]
KEEP = 1000
MIN_JOBS = 300

TECH = {  # label: regex on lower-cased title + description (+ listed skills)
    "Python": r"\bpython\b",
    "LLMs and prompting": r"\b(llms?|large language models?|prompt engineering|prompting|gpt-?\d|openai|anthropic|claude|gemini|llama)\b",
    "Generative AI": r"\b(generative ai|gen ?ai)\b",
    "RAG and vector databases": r"\b(rag|retrieval[- ]augmented|vector (?:db|database|databases|store|search)|embeddings?|pinecone|faiss|chroma|weaviate|pgvector)\b",
    "AI agents and tool calling": r"\b(ai agents?|agentic|tool calling|function calling|langgraph|crewai|autogen|multi[- ]agent)\b",
    "MCP": r"\b(mcp|model context protocol)\b",
    "LangChain or LlamaIndex": r"\b(langchain|llama ?index)\b",
    "APIs and FastAPI": r"\b(fastapi|flask|rest(?:ful)? apis?|microservices?|apis?)\b",
    "SQL": r"\bsql\b",
    "Cloud (AWS, Azure, GCP)": r"\b(aws|azure|gcp|google cloud|sagemaker|bedrock|vertex ai)\b",
    "Docker and Kubernetes": r"\b(docker|kubernetes|k8s|containers?)\b",
    "MLOps and CI/CD": r"\b(mlops|llmops|ci/cd|github actions|mlflow|model deployment|model monitoring)\b",
    "Evaluation and guardrails": r"\b(evals?|evaluation|guardrails|hallucinations?|benchmark\w*)\b",
    "Security, privacy, compliance": r"\b(security|privacy|compliance|gdpr|hipaa|soc ?2|pii|responsible ai)\b",
    "Machine learning (classical)": r"\b(scikit-learn|sklearn|xgboost|random forest|regression|classification|machine learning)\b",
    "Deep learning (PyTorch, TensorFlow)": r"\b(pytorch|tensorflow|keras|deep learning|neural networks?)\b",
    "Fine-tuning": r"\b(fine[- ]?tun\w*|lora|qlora|peft|rlhf)\b",
    "NLP": r"\b(nlp|natural language processing)\b",
    "Computer vision": r"\b(computer vision|opencv|image recognition|object detection)\b",
    "Data engineering (Spark, Airflow)": r"\b(spark|pyspark|airflow|databricks|snowflake|etl|data pipelines?)\b",
}
CORE = {  # core (soft) skills, as in the AI engineer roadmap
    "Communication": r"\b(communication skills?|communicat\w+ (?:clearly|effectively)|written and verbal|verbal and written|excellent communication)\b",
    "Stakeholder management": r"\b(stakeholders?|business partners?|client[- ]facing|customer[- ]facing)\b",
    "Problem solving": r"\b(problem[- ]solving|analytical (?:skills|thinking|mindset)|critical thinking)\b",
    "Collaboration": r"\b(cross[- ]functional|collaborat\w+|team ?player|teamwork)\b",
    "Ownership": r"\b(ownership|self[- ]starter|self[- ]motivated|proactive|fast[- ]paced|independently)\b",
    "Product thinking": r"\b(product (?:sense|thinking|mindset)|business (?:understanding|acumen|value|impact)|user needs|customer needs)\b",
    "Documentation and presenting": r"\b(documentation|technical writing|present(?:ing|ations?) to|demos?)\b",
    "Mentoring and leadership": r"\b(mentor\w*|lead(?:ing)? (?:a )?team|leadership|coach\w*)\b",
    "Learning agility": r"\b(continuous learning|learn quickly|quick learner|stay (?:up[- ]to[- ]date|current)|keep up with)\b",
}
SKILLS = {**TECH, **CORE}
RX = {k: re.compile(v, re.I) for k, v in SKILLS.items()}
RELEVANT = re.compile(r"\b(ai|a\.i\.|ml|machine learning|gen ?ai|generative|llm|artificial intelligence|data scien\w*|nlp|deep learning|mlops|computer vision|prompt)\b", re.I)


def call(url, data=None, timeout=600):
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {TOKEN}"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())

def scrape(actor, inp):
    # Runs the actor, waits for it, returns its items. maxTotalChargeUsd caps the spend per run.
    q = urllib.parse.urlencode({"maxTotalChargeUsd": "1", "timeout": "540", "format": "json", "clean": "1"})
    return call(f"{API}/acts/{actor}/run-sync-get-dataset-items?{q}", inp)

def dataset(ds):
    return call(f"{API}/datasets/{ds}/items?format=json&clean=1")

def g(d, path, default=""):
    for p in path.split("."):
        if isinstance(d, dict):
            d = d.get(p)
        else:
            return default
    return d if d not in (None, "") else default

def norm(src, region, it):
    if src == "LinkedIn":
        return dict(title=g(it, "title"), company=g(it, "companyName"), location=g(it, "location"),
                    posted=str(g(it, "postedDate"))[:10], url=g(it, "url"), text=g(it, "description"))
    if src == "Naukri":
        locs = it.get("locations") or []
        loc = ", ".join(l if isinstance(l, str) else l.get("label", "") for l in locs) if isinstance(locs, list) else str(locs)
        sk = " ".join(s if isinstance(s, str) else s.get("label", "") for s in (it.get("skills") or []))
        return dict(title=g(it, "title"), company=g(it, "company.name"), location=loc,
                    posted=g(it, "createdDate"), url=g(it, "url"),
                    text=html.unescape(re.sub("<[^>]+>", " ", str(g(it, "description.full")))) + " " + sk)
    if src == "Indeed":
        loc = ", ".join(x for x in [g(it, "location.city"), g(it, "location.countryName")] if x)
        return dict(title=g(it, "title"), company=g(it, "employer.name"), location=loc,
                    posted=str(g(it, "datePublished"))[:10], url=g(it, "url") or g(it, "jobUrl"), text=g(it, "description.text"))
    if src == "Glassdoor":
        age = g(it, "ageInDays", 0)
        try:
            posted = (datetime.date.today() - datetime.timedelta(days=int(age))).isoformat()
        except Exception:
            posted = ""
        return dict(title=g(it, "title"), company=g(it, "employer.name"), location=g(it, "location.name"),
                    posted=posted, url=g(it, "seoUrl") or g(it, "url"), text=g(it, "description"))

def iso(v):
    """Dates arrive as ISO strings or epoch seconds/milliseconds. Return YYYY-MM-DD or ''."""
    v = str(v or "").strip()
    if v.isdigit():
        n = int(v)
        n = n / 1000 if n > 10**11 else n
        try:
            return datetime.datetime.fromtimestamp(n, datetime.timezone.utc).date().isoformat()
        except Exception:
            return ""
    return v[:10]

def region_of(country):
    return "India" if country == "India" else "US" if country == "United States" else "Rest of world"

def main():
    if not TOKEN:
        sys.exit("Set APIFY_TOKEN first.")
    reuse = sys.argv[sys.argv.index("--datasets") + 1].split(",") if "--datasets" in sys.argv else None
    if reuse:
        pairs = OLD_ORDER if len(reuse) == len(OLD_ORDER) else [(x[0], x[1]) for x in SOURCES]
        if len(reuse) != len(pairs):
            sys.exit(f"Give {len(OLD_ORDER)} or {len(SOURCES)} dataset ids, in source order.")
        jobs = [(src, country, None, None, ds) for (src, country), ds in zip(pairs, reuse)]
    else:
        jobs = [(src, country, actor, inp, None) for src, country, actor, inp in SOURCES]
    rows, seen, raw, dropped = [], set(), {}, 0
    for src, country, actor, inp, ds in jobs:
        try:
            items = dataset(ds) if ds else scrape(actor, inp)
        except Exception as e:
            print(f"{src} {country}: failed ({e}), skipping"); items = []
        raw[f"{src} {country}"] = raw.get(f"{src} {country}", 0) + len(items)
        for it in items:
            j = norm(src, country, it)
            title = str(j["title"]).strip()
            if not title or not RELEVANT.search(title):
                dropped += 1; continue
            key = (re.sub(r"\W+", "", title.lower()), re.sub(r"\W+", "", str(j["company"]).lower()))
            if key in seen:
                dropped += 1; continue
            seen.add(key)
            blob = (title + " " + str(j["text"])).lower()
            rows.append(dict(title=title, company=str(j["company"]).strip(), location=str(j["location"]).strip(), country=country,
                             region=region_of(country), source=src, posted=iso(j["posted"]), url=j["url"],
                             skills=[k for k, rx in RX.items() if rx.search(blob)]))
    rows.sort(key=lambda r: r["posted"], reverse=True)   # newest first
    rows = rows[:KEEP]                                    # the latest 1,000
    print("scraped", raw, "kept", len(rows), "dropped", dropped)
    if len(rows) < MIN_JOBS:
        sys.exit(f"Only {len(rows)} jobs kept, keeping last week's pulse.")
    old = {}
    try:
        o = json.load(open("data/job-pulse.json"))
        if o.get("tech"):  # only compare like with like (same worldwide, tech/core format)
            old = {s[0]: s[1] for s in o["tech"] + o.get("core", [])}
    except Exception:
        pass
    def shares(sub, names, flag=False):
        m = len(sub) or 1
        out = sorted([[k, round(100 * sum(1 for r in sub if k in r["skills"]) / m)] for k in names], key=lambda x: -x[1])
        if flag:
            for s in out:
                if s[0] in old and s[1] - old[s[0]] >= 5:
                    s.append("rising")
        return out
    regions = {}
    for r in rows:
        regions[r["region"]] = regions.get(r["region"], 0) + 1
    countries = {}
    for r in rows:
        countries[r["country"]] = countries.get(r["country"], 0) + 1
    dates = [r["posted"][:10] for r in rows if r["posted"]]
    t = datetime.date.today()
    pulse = dict(updated=f"{t.day} {t.strftime('%b %Y')}", date=t.isoformat(), jobs=len(rows), scraped=sum(raw.values()),
                 postedFrom=min(dates) if dates else "", postedTo=max(dates) if dates else "",
                 bySource=raw, regions=regions, countries=dict(sorted(countries.items(), key=lambda x: -x[1])),
                 source="LinkedIn, Naukri, Indeed and Glassdoor",
                 tech=shares(rows, TECH, True), core=shares(rows, CORE, True),
                 byRegion={g: {"jobs": regions.get(g, 0), "tech": shares([r for r in rows if r["region"] == g], TECH),
                               "core": shares([r for r in rows if r["region"] == g], CORE)} for g in ["India", "US", "Rest of world"] if regions.get(g)})
    pulse["skills"] = pulse["tech"]  # older pages read "skills"
    os.makedirs("data", exist_ok=True)
    json.dump(pulse, open("data/job-pulse.json", "w", encoding="utf-8"), indent=2)
    with open("data/ai-engineer-jobs.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["title", "company", "location", "country", "source", "posted", "url", "skills"])
        for r in rows:
            w.writerow([r["title"], r["company"], r["location"], r["country"], r["source"], r["posted"], r["url"], "; ".join(r["skills"])])
    print("wrote data/job-pulse.json and data/ai-engineer-jobs.csv:", len(rows), "jobs", regions)
    for s in pulse["tech"][:10] + pulse["core"][:5]:
        print(" ", s)

if __name__ == "__main__":
    main()
