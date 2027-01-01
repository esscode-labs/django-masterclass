"""Lab 15 reference solution."""

import math

SENSITIVE = ("password", "token", "secret", "authorization", "cookie", "api_key")


def scrub(record):
    if isinstance(record, dict):
        return {
            k: ("[redacted]" if any(s in str(k).lower() for s in SENSITIVE) else scrub(v))
            for k, v in record.items()
        }
    if isinstance(record, list):
        return [scrub(x) for x in record]
    return record


def percentile(values, q):
    ordered = sorted(values)
    rank = math.ceil(q / 100 * len(ordered))
    return ordered[max(rank, 1) - 1]


def should_alert(latencies, limit, min_samples):
    if len(latencies) < min_samples:
        return False
    return percentile(latencies, 95) > limit
