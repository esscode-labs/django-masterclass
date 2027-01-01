# Lab 14: Build a risk map of endpoints

Lesson 14 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-14/` (the expected answers are used only by the check).

1. Open `risk_map.py` and read the four rules.
2. Fill `risk_map(endpoints)`: each endpoint is a dictionary of facts. Return sorted strings shaped `METHOD /path:CODE`.
3. Use only the facts given; do not guess the ones that are missing (treat a missing key as false).
4. Run `python -m checks lab-14`.

## Expected result

The check prints `PASS lab-14`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-14
```

The reference answer is in `solutions/lab-14-risk-map/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
