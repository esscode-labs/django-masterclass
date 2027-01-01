"""Lab 10: Scan DRF serializers and viewsets."""

from .vlib import call, compare_codes, fx, student_fn


def check(d):
    fn = student_fn(d, "drf_scan.py", "scan")
    data = fx("lab-10/scenarios.json")
    exp = fx("lab-10/expected.json")
    for sc in data["scenarios"]:
        compare_codes(sc["id"], call(fn, *sc["args"]), exp[sc["id"]])
