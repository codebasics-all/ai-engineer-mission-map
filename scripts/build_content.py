"""Check content/mission-map.yaml and publish it as content/mission-map.json (what the page reads).

Also writes content/CONTENT-PACK.md, a readable review copy for the team.
Run locally:  python scripts/build_content.py
On GitHub it runs automatically when the YAML changes (.github/workflows/content.yml).
"""
import json, re, sys, datetime, os
import yaml

SRC, OUT, PACK = "content/mission-map.yaml", "content/mission-map.json", "content/CONTENT-PACK.md"
SKILLS = {"python", "dsa", "git", "sql", "stats", "ml", "genai", "llm", "web", "cloud", "comms"}
TYPES = {"video", "course", "docs", "article", "tool"}
TS = re.compile(r"^(\d+:)?\d{1,2}:\d{2}$")
errors = []

def err(where, msg):
    errors.append(f"{where}: {msg}")

def secs(t):
    p = [int(x) for x in str(t).split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]

def check_link(where, l):
    if not isinstance(l, dict):
        return err(where, "each link needs title, url and type")
    for k in ("title", "url", "type"):
        if not l.get(k):
            err(where, f"link is missing '{k}'")
    if l.get("url") and not str(l["url"]).startswith("http"):
        err(where, f"url must start with http: {l['url']}")
    if l.get("type") and l["type"] not in TYPES:
        err(where, f"type must be one of {sorted(TYPES)}, got '{l['type']}'")
    for k in ("length", "until"):
        if k in l and not TS.match(str(l[k])):
            err(where, f"{k} must look like 1:02:53, got '{l[k]}'")
    last = -1
    for c in l.get("chapters") or []:
        w = f"{where} > chapter '{c.get('title', '?')}'"
        if not TS.match(str(c.get("at", ""))):
            err(w, f"at must look like 0:07:01, got '{c.get('at')}'")
            continue
        if not c.get("title"):
            err(w, "chapter needs a title")
        s = secs(c["at"])
        if s < last:
            err(w, "chapters must be in time order")
        last = s
        c["t"] = s
        if "skip_if" in c and c["skip_if"] not in (1, 2, 3):
            err(w, "skip_if must be 1, 2 or 3")
        if c.get("skill") and c["skill"] not in SKILLS:
            err(w, f"unknown skill '{c['skill']}'")
    if l.get("length"):
        l["len_s"] = secs(l["length"])
    if l.get("until"):
        l["until_s"] = secs(l["until"])

def main():
    try:
        d = yaml.safe_load(open(SRC, encoding="utf-8"))
    except yaml.YAMLError as e:
        sys.exit(f"The YAML file could not be read. Check quotes and indentation near: {e}")
    if d.get("map") != "ai-engineer":
        err("map", "must be ai-engineer")
    ids = set()
    phases = {int(k): v for k, v in (d.get("phases") or {}).items()}
    if sorted(phases) != [1, 2, 3, 4, 5]:
        err("phases", "need names for phases 1 to 5")
    for b in d.get("blocks") or []:
        w = f"block '{b.get('id', '?')}'"
        for k in ("id", "name", "phase", "hours", "why", "links"):
            if not b.get(k):
                err(w, f"missing '{k}'")
        if b.get("id") in ids:
            err(w, "id is used twice")
        ids.add(b.get("id"))
        if b.get("phase") not in (1, 2, 3, 4, 5):
            err(w, "phase must be 1 to 5")
        if not isinstance(b.get("hours"), (int, float)) or b.get("hours", 0) <= 0:
            err(w, "hours must be a number above 0")
        if b.get("skill") and b["skill"] not in SKILLS:
            err(w, f"skill must be one of {sorted(SKILLS)} or empty")
        for l in b.get("links") or []:
            check_link(w, l)
    codes = []
    for m in d.get("missions") or []:
        w = f"mission '{m.get('code', '?')}'"
        codes.append(m.get("code"))
        for k in ("code", "title", "hook", "hours", "repo", "scenario", "build", "interview", "bullet", "datasets"):
            if not m.get(k):
                err(w, f"missing '{k}'")
        for l in m.get("learn") or []:
            check_link(w, l)
    if codes != ["M1", "M2", "M3", "M4"]:
        err("missions", f"need exactly M1, M2, M3, M4 in order, got {codes}")
    for k, v in (d.get("skill_map") or {}).items():
        if isinstance(v, str) and re.fullmatch(r"[a-z0-9]+", v) and v not in ids:
            err(f"skill_map '{k}'", f"no block with id '{v}'")
    if errors:
        print("Content check failed. Nothing was published. Fix these and commit again:\n")
        for e in errors:
            print(" -", e)
        sys.exit(1)

    now = datetime.datetime.now(datetime.timezone.utc)
    d["version"] = os.environ.get("MM_VERSION") or now.strftime("%Y.%m.%d.%H%M")
    d["updated"] = f"{now.day} {now.strftime('%b %Y')}"
    d["phases"] = {str(k): v for k, v in phases.items()}
    json.dump(d, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    write_pack(d)
    print(f"OK. Published version {d['version']}: {len(d['blocks'])} learning blocks, {sum(b['hours'] for b in d['blocks'])} hours, {len(d['missions'])} missions.")

def write_pack(d):
    L = [f"# AI Engineer Mission Map: content pack", "",
         f"Version {d['version']} · {d['updated']} · generated from `content/mission-map.yaml`. Edit the YAML, not this file.", ""]
    for p in range(1, 6):
        L += [f"## Phase {p}: {d['phases'][str(p)]}", ""]
        for b in [b for b in d["blocks"] if b["phase"] == p]:
            L += [f"### {b['name']}  ({b['hours']} h, skill: {b.get('skill') or 'none'}, id: `{b['id']}`)", "", b["why"], ""]
            if b.get("focus"):
                L += [f"Focus: {', '.join(b['focus'])}", ""]
            for l in b["links"]:
                L.append(f"- [{l['title']}]({l['url']}) ({l['type']}{', ' + l['length'] if l.get('length') else ''}){' · ' + l['note'] if l.get('note') else ''}")
                for c in l.get("chapters") or []:
                    sk = f" · skip at level {c['skip_if']}+" + (f" in {c['skill']}" if c.get("skill") else "") if c.get("skip_if") else " · always watch"
                    L.append(f"  - {c['at']} {c['title']}{sk}")
            L += ["", f"Done when: {b.get('task', '')}", ""]
        if p <= 4:
            m = d["missions"][p - 1]
            L += [f"### Mission {p}: {m['title']} ({m['hours']} h)", "", m["scenario"], "", "Build:"] + [f"- {x}" for x in m["build"]] + [""]
    L += ["## What 1,000 job posts map to (skill_map)", ""] + [f"- {k} → {v}" for k, v in d["skill_map"].items()]
    open(PACK, "w", encoding="utf-8").write("\n".join(L) + "\n")

if __name__ == "__main__":
    main()
