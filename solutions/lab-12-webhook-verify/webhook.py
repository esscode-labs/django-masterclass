"""Lab 12 reference solution."""

import hashlib
import hmac


def sign(secret, timestamp, body):
    msg = (str(timestamp) + "." + body).encode()
    return hmac.new(secret.encode(), msg, hashlib.sha256).hexdigest()


def verify(secret, header, body, now, tolerance):
    parts = (header or "").split(",")
    if len(parts) != 2 or not parts[0].startswith("t=") or not parts[1].startswith("v1="):
        return ["BAD_HEADER"]
    try:
        t = int(parts[0][2:])
    except ValueError:
        return ["BAD_HEADER"]
    given = parts[1][3:]
    codes = []
    if abs(now - t) > tolerance:
        codes.append("STALE")
    if not hmac.compare_digest(given.encode(), sign(secret, t, body).encode()):
        codes.append("BAD_SIGNATURE")
    return sorted(codes)
