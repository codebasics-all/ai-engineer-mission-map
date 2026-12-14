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
SOURCES = [  # (source, region, actor, input)
    ("LinkedIn", "India", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "India", "datePosted": "r2592000", "limit": 100}),
    ("LinkedIn", "US", "valig~linkedin-jobs-scraper", {"keywords": KEYWORDS, "location": "United States", "datePosted": "r2592000", "limit": 100}),
    ("Naukri", "India", "valig~naukri-jobs-scraper", {"keywords": KEYWORDS, "jobAge": "30", "sort": "f", "limit": 200}),
    ("Indeed", "India", "valig~indeed-jobs-scraper", {"title": KEYWORDS, "country": "in", "datePosted": "14", "limit": 200}),
    ("Indeed", "US", "valig~indeed-jobs-scraper", {"title": KEYWORDS, "country": "us", "datePosted": "14", "limit": 200}),
    ("Glassdoor", "US", "valig~glassdoor-jobs-scraper", {"keywords": KEYWORDS, "location": "United States", "daysOld": 30, "sortBy": "date_desc", "limit": 200}),
]
MIN_JOBS = 300

SKILLS = {  # label: regex on lower-cased title + description (+ listed skills)
    "Python": r"\bpython\b",
    "LLMs and prompting": r"\b(llms?|large language models?|prompt engineering|prompting|gpt-?\d|openai|anthropic|claude|gemini|llama)\b",
    "Generative AI": r"\b(generative ai|gen ?ai)\b",
    "RAG and vector databases": r"\b(rag|retrieval[- ]augmented|vector (?:db|database|databases|store|search)|embeddings?|pinecone|faiss|chroma|weaviate|pgvector)\b",
    "AI agents and tool calling": r"\b(agents?|agentic|tool calling|function calling|langgraph|crewai|autogen|mcp)\b",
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
    "Communication and stakeholders": r"\b(communication skills|stakeholders?|cross[- ]functional|collaborat\w+)\b",
}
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
                    posted=str(g(it, "createdDate"))[:10], url=g(it, "url"),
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

def main():
    if not TOKEN:
        sys.exit("Set APIFY_TOKEN first.")
    reuse = sys.argv[sys.argv.index("--datasets") + 1].split(",") if "--datasets" in sys.argv else None
    rows, seen, raw, dropped = [], set(), {}, 0
    for i, (src, region, actor, inp) in enumerate(SOURCES):
        try:
            items = dataset(reuse[i]) if reuse else scrape(actor, inp)
        except Exception as e:
            print(f"{src} {region}: failed ({e}), skipping"); items = []
        raw[f"{src} {region}"] = len(items)
        for it in items:
            j = norm(src, region, it)
            title = str(j["title"]).strip()
            if not title or not RELEVANT.search(title):
                dropped += 1; continue
            key = (re.sub(r"\W+", "", title.lower()), re.sub(r"\W+", "", str(j["company"]).lower()))
            if key in seen:
                dropped += 1; continue
            seen.add(key)
            blob = (title + " " + str(j["text"])).lower()
            rows.append(dict(title=title, company=str(j["company"]).strip(), location=str(j["location"]).strip(), region=region,
                             source=src, posted=j["posted"], url=j["url"], skills=[k for k, rx in RX.items() if rx.search(blob)]))
    print("scraped", raw, "kept", len(rows), "dropped", dropped)
    if len(rows) < MIN_JOBS:
        sys.exit(f"Only {len(rows)} jobs kept, keeping last week's pulse.")
    def shares(sub):
        m = len(sub) or 1
        return sorted([[k, round(100 * sum(1 for r in sub if k in r["skills"]) / m)] for k in SKILLS], key=lambda x: -x[1])
    old = {}
    try:
        old = {s[0]: s[1] for s in json.load(open("data/job-pulse.json"))["skills"]}
    except Exception:
        pass
    allsh = shares(rows)
    for s in allsh:  # flag skills that grew 5+ points since last week
        if s[0] in old and s[1] - old[s[0]] >= 5:
            s.append("rising")
    t = datetime.date.today()
    pulse = dict(updated=f"{t.day} {t.strftime('%b %Y')}", date=t.isoformat(), jobs=len(rows), scraped=sum(raw.values()), bySource=raw,
                 regions={"India": sum(r["region"] == "India" for r in rows), "US": sum(r["region"] == "US" for r in rows)},
                 source="LinkedIn, Naukri and Indeed (India); LinkedIn, Indeed and Glassdoor (US). AI engineer job posts from the last 30 days.",
                 skills=allsh, india=shares([r for r in rows if r["region"] == "India"]), us=shares([r for r in rows if r["region"] == "US"]))
    os.makedirs("data", exist_ok=True)
    json.dump(pulse, open("data/job-pulse.json", "w", encoding="utf-8"), indent=2)
    with open("data/ai-engineer-jobs.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["title", "company", "location", "region", "source", "posted", "url", "skills"])
        for r in rows:
            w.writerow([r["title"], r["company"], r["location"], r["region"], r["source"], r["posted"], r["url"], "; ".join(r["skills"])])
    print("wrote data/job-pulse.json and data/ai-engineer-jobs.csv:", len(rows), "jobs")
    for s in allsh[:12]:
        print(" ", s)

if __name__ == "__main__":
    main()
