"""Shared settings. Pick your domain in .env (retail, finance, health, food, mfg, hr)."""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
ROOT = Path(__file__).resolve().parents[1]
DOMAIN = os.getenv("DOMAIN", "retail")
DATA = ROOT / "data" / DOMAIN
DOCS = DATA / "docs"
DB_DIR = ROOT / "chroma_db" / DOMAIN
