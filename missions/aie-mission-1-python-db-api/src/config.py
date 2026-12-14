"""Shared settings. Pick your industry in .env (retail, finance, health, food, mfg, hr)."""
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

load_dotenv()
ROOT = Path(__file__).resolve().parents[1]
DOMAIN = os.getenv("DOMAIN", "retail")
DATA = ROOT / "data" / DOMAIN

# domain.yaml tells you the table and column names for your industry.
SPEC = yaml.safe_load(open(DATA / "domain.yaml", encoding="utf-8"))
PEOPLE, THINGS, RECORDS, REPORTS = SPEC["people"], SPEC["things"], SPEC["records"], SPEC["reports"]


def db_path() -> Path:
    """The SQLite file. Tests point DB_PATH at a temporary file."""
    return Path(os.getenv("DB_PATH", str(ROOT / f"{DOMAIN}.db")))
