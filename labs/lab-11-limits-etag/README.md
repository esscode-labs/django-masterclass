# Lab 11: Throttle with a token bucket and answer with an ETag

Lesson 11 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-11/` (the expected answers are used only by the check).

1. Open `limits.py` and read the three functions.
2. Fill `allow(bucket, now, rate, burst)`: refill the tokens for the time that passed (never above `burst`), spend one token when at least 1 is available, and return `(allowed, new_bucket)`.
3. Fill `etag_for(body)` (a quoted, 16-character prefix of the SHA-256 hex of the bytes) and `conditional_status(if_none_match, body)` (304 when the header names the current ETag, a weak `W/` prefix or the list form counts, `*` matches anything; otherwise 200).
4. Run `python -m checks lab-11`.

## Expected result

The check prints `PASS lab-11`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-11
```

The reference answer is in `solutions/lab-11-limits-etag/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
