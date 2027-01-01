"""Lab 11 starter: a token bucket and conditional GET (standard library only).

allow(bucket, now, rate, burst) -> (allowed, new_bucket)
    bucket is {"tokens": number, "ts": number}; rate is tokens per second; burst is the bucket size.
    tokens = min(burst, tokens + (now - ts) * rate); if tokens >= 1 spend one and allow, else deny (spend nothing).
    The new bucket always carries ts = now. Do not change the dict you were given: return a new one.
etag_for(body) -> str
    body is bytes. Return '"' + first 16 hex characters of sha256(body) + '"'.
conditional_status(if_none_match, body) -> 200 or 304
    if_none_match is the request header text or None. Split on commas, strip spaces, drop a leading "W/".
    "*" or the current etag_for(body) means 304, otherwise 200.
"""

import hashlib


def allow(bucket, now, rate, burst):
    return True, bucket


def etag_for(body):
    return ""


def conditional_status(if_none_match, body):
    return 200
