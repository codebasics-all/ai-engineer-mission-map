"""Layer 2: a trained model. Cheap and fast. Handles the varied, free-form lines.
Train: python src/ml_layer.py
"""
import os, pickle
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / os.getenv("DOMAIN", "retail")
MODEL = ROOT / "models" / f"ml_{os.getenv('DOMAIN', 'retail')}.pkl"

def train():
    df = pd.read_csv(DATA / "logs_10000.csv")
    # TODO:
    # 1. Train/test split (stratify by label).
    # 2. Start simple: TfidfVectorizer + LogisticRegression. Then try sentence-transformers embeddings.
    # 3. Log params and metrics with MLflow (mlflow.start_run()).
    # 4. Save the best model to MODEL with pickle.
    raise NotImplementedError

_model = None
def classify(line: str):
    """Return (label, confidence). Use predict_proba for confidence."""
    global _model
    if _model is None:
        _model = pickle.load(open(MODEL, "rb"))
    # TODO
    raise NotImplementedError

if __name__ == "__main__":
    train()
