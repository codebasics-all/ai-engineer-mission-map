"""Layer 1: regex. Free and instant. Catch the obvious, structured lines.
Return (label, confidence) or (None, 0.0) if no rule matches.
"""
import re

RULES = [
    (re.compile(r"code=(PAY_DECLINED|INSUFFICIENT_FUNDS|GATEWAY_5XX)"), "payment_failure"),
    (re.compile(r"code=(UPSTREAM_TIMEOUT|DB_TIMEOUT|READ_TIMEOUT)"), "timeout"),
    # TODO: add rules for auth_failure, capacity_issue, data_sync_error, security_alert and info.
    # Look at 200 lines first. Only write a rule when you are sure it never misfires.
]

def classify(line: str):
    for pattern, label in RULES:
        if pattern.search(line):
            return label, 1.0
    return None, 0.0
