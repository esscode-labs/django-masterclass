"""Lab 2: Audit services and selectors."""

from .vlib import call, compare_codes, fx, student_fn


def check(d):
    fn = student_fn(d, "service_audit.py", "audit")
    data = fx("lab-02/scenarios.json")
    exp = fx("lab-02/expected.json")
    for sc in data["scenarios"]:
        compare_codes(sc["id"], call(fn, *sc["args"]), exp[sc["id"]])
