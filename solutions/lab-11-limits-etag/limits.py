"""Lab 11 reference solution."""

import hashlib


def allow(bucket, now, rate, burst):
    tokens = min(burst, bucket["tokens"] + (now - bucket["ts"]) * rate)
    if tokens >= 1:
        return True, {"tokens": tokens - 1, "ts": now}
    return False, {"tokens": tokens, "ts": now}


def etag_for(body):
    return '"' + hashlib.sha256(body).hexdigest()[:16] + '"'


def conditional_status(if_none_match, body):
    if not if_none_match:
        return 200
    current = etag_for(body)
    for part in if_none_match.split(","):
        tag = part.strip()
        if tag.startswith("W/"):
            tag = tag[2:]
        if tag == "*" or tag == current:
            return 304
    return 200
