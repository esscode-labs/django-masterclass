"""Lab 13: Review a test file for weak tests."""

from .vlib import call, compare_codes, fx, student_fn


def check(d):
    fn = student_fn(d, "test_review.py", "review")
    data = fx("lab-13/scenarios.json")
    exp = fx("lab-13/expected.json")
    for sc in data["scenarios"]:
        compare_codes(sc["id"], call(fn, *sc["args"]), exp[sc["id"]])
