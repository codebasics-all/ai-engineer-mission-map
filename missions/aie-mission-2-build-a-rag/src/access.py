"""Role-based access control. This part is done for you: read it, then use it in retrieve.py."""
import yaml
from config import DATA

DEPT_BY_DOC = {
    "01_refund_and_returns_policy.pdf": "support", "02_service_levels.pdf": "support",
    "03_leave_policy.pdf": "hr", "04_travel_and_expense_policy.pdf": "finance",
    "05_data_privacy_policy.pdf": "general", "06_brand_and_campaign_guidelines.pdf": "general",
    "07_procurement_policy.pdf": "finance", "08_it_security_sop.pdf": "general",
    "09_code_of_conduct.pdf": "general", "10_quarterly_business_review.pdf": "leadership",
}

def load_roles() -> dict[str, list[str]]:
    with open(DATA / "roles.yaml") as f:
        return {role: spec["can_see"] for role, spec in yaml.safe_load(f).items()}

def allowed_departments(role: str) -> list[str]:
    roles = load_roles()
    if role not in roles:
        raise ValueError(f"Unknown role '{role}'. Valid roles: {list(roles)}")
    return roles[role]
