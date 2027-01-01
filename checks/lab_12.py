"""Lab 12: webhook signature verification."""

from .lib import need
from .vlib import call, fx, student_fn


def check(d):
    data = fx("lab-12/scenarios.json")
    sign = student_fn(d, "webhook.py", "sign")
    verify = student_fn(d, "webhook.py", "verify")
    for sc in data["sign"]:
        got = call(sign, data["secret"], sc["t"], sc["body"])
        need(got == sc["expected"], f"sign {sc['id']}: got {got!r}", "HMAC-SHA256 over str(t) + '.' + body with the secret as key, as hexdigest()")
    for sc in data["verify"]:
        got = call(verify, data["secret"], sc["header"], sc["body"], sc["now"], sc["tolerance"])
        need(isinstance(got, list) and got == sc["expected"], f"verify {sc['id']}: got {got}, expected {sc['expected']}",
             "check the header shape first, then the age, then the signature with hmac.compare_digest")
