# Lab 15: Scrub logs and decide when to alert

Lesson 15 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-15/` (the expected answers are used only by the check).

1. Open `obs.py` and read the three functions.
2. Fill `scrub(record)`: return a copy where every value whose key contains `password`, `token`, `secret`, `authorization`, `cookie` or `api_key` (any case) is replaced by `[redacted]`, also inside nested dictionaries and lists.
3. Fill `percentile(values, q)` (nearest rank) and `should_alert(latencies, limit, min_samples)`.
4. Run `python -m checks lab-15`.

## Expected result

The check prints `PASS lab-15`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-15
```

The reference answer is in `solutions/lab-15-observability/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
