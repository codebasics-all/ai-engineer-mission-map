import pathlib, pandas as pd
ROOT = pathlib.Path(__file__).resolve().parents[1] / "data"
LABELS = {"payment_failure", "auth_failure", "timeout", "capacity_issue", "data_sync_error", "security_alert", "info"}

def test_every_domain_has_data():
    for d in ["retail", "finance", "health", "food", "mfg", "hr"]:
        df = pd.read_csv(ROOT / d / "logs_10000.csv")
        assert len(df) == 10000 and set(df.label) <= LABELS
