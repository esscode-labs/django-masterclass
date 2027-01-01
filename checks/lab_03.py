"""Lab 3: Lint a feature flag registry."""

from .vlib import call, compare_codes, fx, student_fn


def check(d):
    fn = student_fn(d, "flag_lint.py", "lint")
    data = fx("lab-03/scenarios.json")
    exp = fx("lab-03/expected.json")
    for sc in data["scenarios"]:
        compare_codes(sc["id"], call(fn, *sc["args"]), exp[sc["id"]])
