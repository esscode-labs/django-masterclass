"""Lab 9: Decide what a scheduled job should do now."""

from .lib import need
from .vlib import call, fx, student_fn


def check(d):
    fn = student_fn(d, "schedule.py", "decide")
    data = fx("lab-09/scenarios.json")
    exp = fx("lab-09/expected.json")
    for sc in data["scenarios"]:
        got = call(fn, *sc["args"])
        need(
            got == exp[sc["id"]],
            f"scenario {sc['id']}: got {got!r}, expected {exp[sc['id']]!r}",
            "re-read the rules in the starter, in order, and look at that scenario's input once more",
        )
