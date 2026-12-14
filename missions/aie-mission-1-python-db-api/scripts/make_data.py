"""Generate the main records table (orders, transactions, appointments, ...) for one industry.

The kit already ships 1,000 records per industry. Run this to make a bigger table,
for example to test how fast your reports are with a million rows:

    python scripts/make_data.py --domain retail --rows 1000000

All data is synthetic. Company names are fictional.
"""
import argparse, csv, datetime as dt, math, pathlib, random
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]


def amount_for(domain, thing, rnd):
    """Return (amount, extra_columns) for one record."""
    if domain == "retail":
        qty = rnd.choices([1, 2, 3], [0.75, 0.2, 0.05])[0]
        return int(thing["price"]) * qty, {"quantity": qty}
    if domain == "finance":
        return round(math.exp(rnd.uniform(math.log(150), math.log(60000)))), {}
    if domain == "health":
        return int(thing["fee"]), {}
    if domain == "food":
        return rnd.randint(15, 160) * 10, {}
    if domain == "mfg":
        return rnd.randint(4, 200) * 500, {}
    if domain == "hr":
        return rnd.choices(range(1, 11), [20, 18, 14, 10, 12, 6, 4, 4, 3, 9])[0], {}
    raise ValueError(domain)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--domain", default="retail", choices=["retail", "finance", "health", "food", "mfg", "hr"])
    ap.add_argument("--rows", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--start", default="2026-10-01")
    ap.add_argument("--end", default="2026-12-10")
    args = ap.parse_args()

    data = ROOT / "data" / args.domain
    spec = yaml.safe_load(open(data / "domain.yaml", encoding="utf-8"))
    rec = spec["records"]
    people = list(csv.DictReader(open(data / spec["people"]["csv"], encoding="utf-8")))
    things = list(csv.DictReader(open(data / spec["things"]["csv"], encoding="utf-8")))

    rnd = random.Random(args.seed)
    # Some products, doctors, machines... are far more popular than others.
    popularity = [1 / (i + 1) ** 0.8 for i in range(len(things))]
    rnd.shuffle(popularity)
    start = dt.date.fromisoformat(args.start)
    days = (dt.date.fromisoformat(args.end) - start).days + 1

    rows = []
    for _ in range(args.rows):
        person = rnd.choice(people)
        if args.domain == "hr":   # leave goes to the employee's own department
            thing = next(t for t in things if t[rec["thing"]] == person["department_id"])
        else:
            thing = rnd.choices(things, popularity)[0]
        amount, extra = amount_for(args.domain, thing, rnd)
        date = start + dt.timedelta(days=rnd.randrange(days))
        status = rnd.choices(rec["statuses"], rec["status_weights"])[0]
        row = {rec["key"]: None, rec["person"]: person[spec["people"]["key"]],
               rec["thing"]: thing[spec["things"]["key"]], rec["date"]: date.isoformat()}
        row.update(extra)
        row.update({rec["amount"]: amount, rec["status"]: status})
        rows.append(row)
    rows.sort(key=lambda r: r[rec["date"]])
    for i, row in enumerate(rows):   # ids go up with the date, like a real system
        row[rec["key"]] = f'{rec["id_prefix"]}{10001 + i}'

    out = data / rec["csv"]
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows):,} rows to {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
