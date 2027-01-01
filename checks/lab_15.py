"""Lab 15: scrub, percentile, alert."""

import copy

from .lib import need
from .vlib import call, fx, student_fn


def check(d):
    data = fx("lab-15/scenarios.json")
    scrub = student_fn(d, "obs.py", "scrub")
    pct = student_fn(d, "obs.py", "percentile")
    alert = student_fn(d, "obs.py", "should_alert")
    for sc in data["scrub"]:
        original = copy.deepcopy(sc["record"])
        got = call(scrub, sc["record"])
        need(sc["record"] == original, f"scrub {sc['id']}: the input was changed", "build new dicts and lists; never edit the record you were given")
        need(got == sc["expected"], f"scrub {sc['id']}: got {got}, expected {sc['expected']}",
             "match on the lower-cased KEY, also inside nested dicts and lists")
    for sc in data["percentile"]:
        got = call(pct, sc["values"], sc["q"])
        need(got == sc["expected"], f"percentile {sc['q']} of {sc['values']}: got {got}, expected {sc['expected']}", "rank = ceil(q / 100 * n); take values[rank - 1] of the sorted list")
    for sc in data["alert"]:
        got = call(alert, sc["latencies"], sc["limit"], sc["min_samples"])
        need(got is sc["expected"], f"alert {sc['id']}: got {got!r}, expected {sc['expected']!r}", "too few samples means no alert; otherwise compare p95 with the limit")
