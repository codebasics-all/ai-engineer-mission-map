import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
from access import allowed_departments, load_roles

def test_five_roles():
    assert len(load_roles()) == 5

def test_employee_cannot_see_finance():
    assert "finance" not in allowed_departments("employee")

def test_leadership_sees_everything():
    assert {"general", "support", "finance", "hr", "leadership"} <= set(allowed_departments("leadership"))
