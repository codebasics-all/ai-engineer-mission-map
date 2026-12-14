import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import regex_layer

def test_payment_rule():
    assert regex_layer.classify("2026-11-03T10:00:00Z ERROR checkout code=PAY_DECLINED ord=ORD-1")[0] == "payment_failure"

def test_no_match_returns_none():
    assert regex_layer.classify("cust says money gone pls chk")[0] is None
