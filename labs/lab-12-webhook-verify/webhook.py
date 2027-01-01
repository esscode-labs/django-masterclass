"""Lab 12 starter: sign and verify a webhook (standard library only).

sign(secret, timestamp, body) -> hex string
    HMAC-SHA256 with key secret.encode() over (str(timestamp) + "." + body).encode(), as hexdigest().
verify(secret, header, body, now, tolerance) -> sorted list of codes (empty = valid)
    header is "t=<integer>,v1=<hex>" (two parts in that order). If it does not look like that: ["BAD_HEADER"] and stop.
    STALE          abs(now - t) > tolerance
    BAD_SIGNATURE  v1 differs from sign(secret, t, body); compare with hmac.compare_digest, never ==
    A stale request with a good signature is ["STALE"]; a stale request with a bad signature is both codes, sorted.
"""

import hashlib
import hmac


def sign(secret, timestamp, body):
    return ""


def verify(secret, header, body, now, tolerance):
    return []
