# Lab 8: Handle each message once and retry with backoff

Lesson 8 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-08/` (the expected answers are used only by the check).

1. Open `once.py`. The table `processed(key TEXT PRIMARY KEY)` remembers handled messages.
2. Fill `handle_once(conn, key, work)`: in one `with conn:` block insert the key and call `work(conn)`. A duplicate key returns `duplicate` without calling `work`; when `work` raises, nothing is kept (neither the key nor the effect) and the error is raised again; success returns `done`.
3. Fill `backoff(attempt, base, cap)`: `min(cap, base * 2 ** attempt)` (no randomness here, so the check is exact).
4. Run `python -m checks lab-08`.

## Expected result

The check prints `PASS lab-08`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-08
```

The reference answer is in `solutions/lab-08-idempotency/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
