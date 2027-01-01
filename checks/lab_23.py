"""Lab 23: the behaviour score. Three grades out of 100 from the REAL tests of labs 19 to 22 and 24.

Unlike lab 18 (a reading of code shape), each point here is a test that ran your code against Django, Celery and DRF:
data (labs 19, 20 and 24), background work (lab 21) and API (lab 22). Still a course score on a small project, not a
review of a production system."""

from .lib import need
from .real import run_tests, sibling

GROUPS = (
    (
        "data",
        (
            ("lab-19-", "test_lab_19.py"),
            ("lab-20-", "test_lab_20.py"),
            ("lab-24-", "test_lab_24.py"),
        ),
    ),
    ("background work", (("lab-21-", "test_lab_21.py"),)),
    ("API", (("lab-22-", "test_lab_22.py"),)),
)


def scores(d):
    result, failing = {}, []
    for label, parts in GROUPS:
        passed = total = 0
        for prefix, test_file in parts:
            for name, ok, _msg in run_tests(test_file, sibling(d, prefix)):
                total += 1
                passed += ok
                if not ok:
                    failing.append(name)
        result[label] = round(100 * passed / total) if total else 0
    return result, failing


def check(d):
    sc, failing = scores(d)
    line = ", ".join(f"{k} {v}" for k, v in sc.items())
    print(f"scores: {line}")
    need(
        all(v == 100 for v in sc.values()),
        f"scores: {line}. Failing tests: {', '.join(failing)}",
        "run the lab that owns the failing test (19, 20 and 24 data, 21 background work, 22 API), fix it, then score again",
    )
