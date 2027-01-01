"""Lab 15 starter: scrub log records and decide when to alert (standard library only).

scrub(record) -> new structure
    dicts and lists may be nested. A dict value whose KEY (lower-cased) contains password, token, secret,
    authorization, cookie or api_key becomes the string "[redacted]". Other values are kept. Do not change the input.
percentile(values, q) -> number
    Nearest rank: sort the values, rank = ceil(q / 100 * n), return values[rank - 1]. (math.ceil)
should_alert(latencies, limit, min_samples) -> bool
    False when there are fewer than min_samples values (too little data to judge);
    otherwise True when percentile(latencies, 95) is greater than limit.
"""

import math

SENSITIVE = ("password", "token", "secret", "authorization", "cookie", "api_key")


def scrub(record):
    return record


def percentile(values, q):
    return 0


def should_alert(latencies, limit, min_samples):
    return False
