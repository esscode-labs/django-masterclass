"""Lab 14: Build a risk map of endpoints."""

from .vlib import call, compare_codes, fx, student_fn


def check(d):
    fn = student_fn(d, "risk_map.py", "risk_map")
    data = fx("lab-14/scenarios.json")
    exp = fx("lab-14/expected.json")
    for sc in data["scenarios"]:
        compare_codes(sc["id"], call(fn, *sc["args"]), exp[sc["id"]])
