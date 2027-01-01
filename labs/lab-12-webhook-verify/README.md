# Lab 12: Verify a signed webhook

Lesson 12 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-12/` (the expected answers are used only by the check).

1. Open `webhook.py`. The fake secret in the fixtures is not a real key.
2. Fill `sign(secret, timestamp, body)`: HMAC-SHA256 of `timestamp + "." + body`, as hex.
3. Fill `verify(secret, header, body, now, tolerance)`: the header looks like `t=<number>,v1=<hex>`. Return a sorted list of codes: `BAD_HEADER`, `STALE`, `BAD_SIGNATURE`; an empty list means valid. Compare with `hmac.compare_digest`.
4. Run `python -m checks lab-12`.

## Expected result

The check prints `PASS lab-12`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-12
```

The reference answer is in `solutions/lab-12-webhook-verify/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
