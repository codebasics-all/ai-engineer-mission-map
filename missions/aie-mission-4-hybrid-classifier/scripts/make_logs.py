"""Generate synthetic, labelled log lines for Mission 4.

Usage:
    python scripts/make_logs.py --domain retail --rows 100000            # full dataset
    python scripts/make_logs.py --domain retail --rows 2000 --rare-only  # extra rare, messy cases

Three kinds of lines, like real systems:
  * structured lines a regex can catch (about 60%)
  * free-form service messages an ML model learns (about 35%)
  * rare, messy human notes only an LLM reads well (about 5%)
"""
import argparse, csv, random, datetime, pathlib

LABELS = ["payment_failure", "auth_failure", "timeout", "capacity_issue", "data_sync_error", "security_alert", "info"]
FLAVOUR = {
    "retail": dict(svc=["checkout", "cart", "catalog", "warehouse", "courier"], cap="out of stock", ent="order", pre="ORD"),
    "finance": dict(svc=["upi-gateway", "card-auth", "core-banking", "kyc", "ledger"], cap="daily limit reached", ent="transaction", pre="TXN"),
    "health": dict(svc=["claims", "emr", "pharmacy", "lab", "appointments"], cap="no slots available", ent="claim", pre="CLM"),
    "food": dict(svc=["dispatch", "restaurant", "rider-app", "menu", "payments"], cap="no riders available", ent="order", pre="FO"),
    "mfg": dict(svc=["sap-pm", "plc-gateway", "mes", "inventory", "scheduler"], cap="spare part unavailable", ent="work order", pre="WO"),
    "hr": dict(svc=["hrms", "payroll", "attendance", "benefits", "onboarding"], cap="approval queue full", ent="request", pre="LR"),
}

def structured(r, lab, f, ts, ent_id):
    svc = r.choice(f["svc"])
    code = {"payment_failure": r.choice(["PAY_DECLINED", "INSUFFICIENT_FUNDS", "GATEWAY_5XX"]),
            "auth_failure": r.choice(["AUTH_INVALID_TOKEN", "AUTH_EXPIRED", "LOGIN_FAILED"]),
            "timeout": r.choice(["UPSTREAM_TIMEOUT", "DB_TIMEOUT", "READ_TIMEOUT"]),
            "capacity_issue": r.choice(["CAPACITY_EXCEEDED", "QUEUE_FULL", "RESOURCE_UNAVAILABLE"]),
            "data_sync_error": r.choice(["SYNC_CONFLICT", "SCHEMA_MISMATCH", "REPLICA_LAG"]),
            "security_alert": r.choice(["BRUTE_FORCE_SUSPECTED", "IP_BLOCKED", "PRIV_ESCALATION"]),
            "info": r.choice(["HEALTH_OK", "JOB_COMPLETED", "CACHE_REFRESHED"])}[lab]
    lvl = "INFO" if lab == "info" else ("WARN" if lab in ("capacity_issue", "data_sync_error") else "ERROR")
    return f"{ts} {lvl} {svc} code={code} {f['pre'].lower()}={ent_id} latency_ms={r.randint(5, 9000)}"

def freeform(r, lab, f, ts, ent_id):
    svc, ent, uid = r.choice(f["svc"]), f["ent"], r.randint(1000, 99999)
    t = {"payment_failure": [f"Could not complete payment for {ent} {ent_id}: issuer said not enough balance", f"{svc}: charge failed for user {uid}, bank returned error 51",
                             f"payment step aborted for {ent_id} after provider responded with decline", f"Refund to original method failed for {ent_id}, retry scheduled"],
         "auth_failure": [f"user {uid} could not sign in, OTP did not match", f"session for user {uid} rejected: token no longer valid", f"{svc} denied request: credentials expired for user {uid}",
                          f"Too many wrong passwords for account {uid}, locked for 15 minutes"],
         "timeout": [f"{svc} took too long to respond while handling {ent_id}", f"call to {r.choice(f['svc'])} did not return within 30s", f"request for {ent_id} hung waiting on database",
                     f"gave up waiting for downstream service after 3 retries ({ent_id})"],
         "capacity_issue": [f"cannot fulfil {ent} {ent_id}: {f['cap']}", f"{svc}: {f['cap']} for region {r.choice(['south', 'west', 'north', 'east'])}", f"worker pool exhausted, {ent_id} queued",
                            f"{f['cap']}, {ent} {ent_id} moved to backlog"],
         "data_sync_error": [f"{ent_id} exists in {svc} but missing in reporting store", f"nightly sync found 42 mismatched rows in {svc}", f"version clash while updating {ent_id}, two writers",
                             f"field 'amount' type changed upstream, sync to warehouse paused"],
         "security_alert": [f"unusual number of login attempts from one IP for user {uid}", f"{svc}: access to admin route attempted by non-admin {uid}", f"API key used from a new country for {svc}",
                            f"possible card testing pattern detected on {ent_id}"],
         "info": [f"{svc} started in 2.1s, all checks green", f"daily report for {svc} generated", f"{ent_id} updated successfully", f"cache warmed for {svc}"]}[lab]
    return f"{ts} {svc}: {r.choice(t)}"

SEEN = {  # messy phrasings that also appear in the training logs
 "payment_failure": ["amt debited 2 times but {ent} not showing", "money gone from acct but app shows failed", "paisa kat gaya but {ent} not confirmed"],
 "auth_failure": ["cant login since morning, otp never comes", "pwd reset link expired again", "app logs him out every 2 min"],
 "timeout": ["screen keeps loading forever after pay", "app stuck on spinner, nothing happens", "page hangs after submit"],
 "capacity_issue": ["system says {cap} even though it showed available", "{cap} again in their area", "long queue, nobody picking up"],
 "data_sync_error": ["report says 120 but app shows 118", "old address still showing after update", "numbers dont match between dashboard and export"],
 "security_alert": ["got otp they never requested", "somebody logged in from a phone they dont own", "weird email asking for card pin"],
 "info": ["all good now, issue resolved", "checking if yesterday's fix is live", "new release went out fine"],
}
UNSEEN = {  # held-out phrasings: only in rare_cases, so a model trained on the logs has not seen them
 "payment_failure": ["bank sms says deducted rs {amt}, your side shows nothing", "card charged but confirmation screen never came", "tried gpay twice, both times cut, no {ent} created", "emi got deducted twice this month"],
 "auth_failure": ["fingerprint login stopped working after update", "keeps saying wrong pin though she typed the same one", "verification code arrives after it already expired", "new phone, cant get past the security question"],
 "timeout": ["clicked confirm and waited 5 mins, then error", "it just sits there thinking, never finishes", "everything super slow since 6pm, half the clicks dont register", "submit button greyed out for ages"],
 "capacity_issue": ["told to try tomorrow, nothing free today", "everything full for the next 3 days near indiranagar", "waitlisted again, 4th attempt", "said demand too high, try later"],
 "data_sync_error": ["paid yesterday but still shows pending in history", "changed phone number, old one still getting sms", "two different totals on web and mobile", "deleted item came back after refresh"],
 "security_alert": ["someone called pretending to be from your team asking for otp", "password changed but she didnt do it", "login alert from delhi, he is in chennai", "lots of small test charges of rs 1 on the card"],
 "info": ["thanks, sorted now", "no action needed, just updating the ticket", "customer only wanted the invoice copy", "closing this, duplicate of yesterday's ticket"],
}
OPENERS = ["cust says ", "customer reports ", "caller: ", "per chat - ", "", "urgent!! ", "pls check: ", "fwd from store team: "]
CLOSERS = ["", " pls chk asap", " 3rd time calling", " kindly help", " ...", " plz revert"]

def typo(r, s):
    if len(s) < 12 or r.random() < .6: return s
    i = r.randint(1, len(s) - 2)
    return s[:i] + s[i + 1] + s[i] + s[i + 2:]

def messy(r, lab, f, ent_id, rare=False):
    pool = UNSEEN if rare else SEEN
    core = r.choice(pool[lab]).format(ent=f"{f['ent']} {ent_id}", cap=f["cap"], amt=r.randint(99, 9999))
    return typo(r, r.choice(OPENERS) + core + r.choice(CLOSERS))

AMBIGUOUS = [  # genuinely tricky lines: the label is the root cause, not the first keyword
 ("timeout", "payment gateway did not respond within 30s for {e}"),
 ("security_alert", "login blocked: 25 failed attempts from one IP for user {u}"),
 ("capacity_issue", "payment queue full, {e} waiting"),
 ("data_sync_error", "refund marked done in ledger but not in app for {e}"),
 ("auth_failure", "token expired mid-checkout for {e}, user sent back to login"),
 ("info", "retry succeeded for {e} after earlier timeout"),
]

def generate(domain, rows, seed=7, rare_only=False):
    r = random.Random(f"{domain}-{seed}-{rare_only}"); f = FLAVOUR[domain]
    start = datetime.datetime(2026, 11, 1)
    weights = [14, 10, 14, 10, 8, 4, 40]
    out = []
    for i in range(rows):
        lab = r.choices(LABELS, weights)[0]
        ts = (start + datetime.timedelta(seconds=r.randint(0, 30 * 86400))).strftime("%Y-%m-%dT%H:%M:%SZ")
        ent_id = f"{f['pre']}-{r.randint(10001, 99999)}"
        kind = "messy" if rare_only else r.choices(["structured", "freeform", "messy"], [60, 35, 5])[0]
        if kind == "freeform" and r.random() < .08:
            lab, tpl = r.choice(AMBIGUOUS); line = f"{ts} {r.choice(f['svc'])}: " + tpl.format(e=ent_id, u=r.randint(1000, 99999))
        elif kind == "structured": line = structured(r, lab, f, ts, ent_id)
        elif kind == "freeform": line = freeform(r, lab, f, ts, ent_id)
        else: line = messy(r, lab, f, ent_id, rare=rare_only)
        out.append({"log_id": f"L{i+1:06d}", "line": line, "label": lab})
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--domain", default="retail", choices=list(FLAVOUR))
    ap.add_argument("--rows", type=int, default=100000)
    ap.add_argument("--rare-only", action="store_true")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    rows = generate(a.domain, a.rows, rare_only=a.rare_only)
    out = pathlib.Path(a.out or f"data/{a.domain}/{'rare_cases' if a.rare_only else 'logs'}_{a.rows}.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["log_id", "line", "label"]); w.writeheader(); w.writerows(rows)
    print(f"wrote {len(rows)} rows to {out}")
