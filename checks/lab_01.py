"""Lab 1: Scan a project for layer breaks."""

from .vlib import call, compare_codes, fx, student_fn


def check(d):
    fn = student_fn(d, "layer_scan.py", "scan")
    data = fx("lab-01/scenarios.json")
    exp = fx("lab-01/expected.json")
    for sc in data["scenarios"]:
        compare_codes(sc["id"], call(fn, *sc["args"]), exp[sc["id"]])
