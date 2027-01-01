"""Lab 7: Scan a tasks file for risky tasks."""

from .vlib import call, compare_codes, fx, student_fn


def check(d):
    fn = student_fn(d, "task_scan.py", "scan")
    data = fx("lab-07/scenarios.json")
    exp = fx("lab-07/expected.json")
    for sc in data["scenarios"]:
        compare_codes(sc["id"], call(fn, *sc["args"]), exp[sc["id"]])
