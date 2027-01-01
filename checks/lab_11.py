"""Lab 11: token bucket and conditional GET."""

from .lib import need
from .vlib import call, fx, student_fn


def check(d):
    data = fx("lab-11/scenarios.json")
    allow = student_fn(d, "limits.py", "allow")
    etag = student_fn(d, "limits.py", "etag_for")
    cond = student_fn(d, "limits.py", "conditional_status")
    for sc in data["allow"]:
        bucket = {"tokens": sc["tokens"], "ts": sc["ts"]}
        before = dict(bucket)
        got = call(allow, bucket, sc["now"], sc["rate"], sc["burst"])
        need(isinstance(got, tuple) and len(got) == 2, f"allow {sc['id']}: return a pair (allowed, new_bucket)", "return True, {...}")
        need(bucket == before, f"allow {sc['id']}: the bucket you were given was changed", "build and return a new dict")
        need(got[0] is sc["allowed"], f"allow {sc['id']}: allowed={got[0]!r}, expected {sc['allowed']!r}",
             "refill first (time passed times rate, never above burst), then spend one token only if 1 or more is there")
        need(abs(got[1]["tokens"] - sc["tokens_after"]) < 1e-9 and got[1]["ts"] == sc["now"],
             f"allow {sc['id']}: new bucket {got[1]}, expected tokens {sc['tokens_after']} and ts {sc['now']}",
             "a denied call spends nothing but still moves ts to now")
    for sc in data["etag"]:
        got = call(etag, sc["body"].encode())
        need(got == sc["expected"], f"etag {sc['id']}: got {got!r}, expected {sc['expected']!r}", "quotes around the first 16 hex characters of sha256")
    for sc in data["conditional"]:
        got = call(cond, sc["header"], sc["body"].encode())
        need(got == sc["expected"], f"conditional {sc['id']}: got {got}, expected {sc['expected']}",
             "drop a W/ prefix, split the list on commas, and let * match anything")
