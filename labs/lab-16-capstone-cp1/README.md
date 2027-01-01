# Lab 16: Capstone checkpoint 1: architecture and data

Lesson 16 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 6 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

1. Open this folder: `models.py`, `selectors.py`, `services.py` and `views.py` are a small slice of the fictional project Rookhill Dispatch. The files are text to read and edit; nothing here runs.
2. Fix the six findings of the starter: a view that touches `.objects`, a service that takes `request`, a selector that writes, a query inside a loop, a service with two writes and no transaction, and SQL glued from user text. `models.py` needs no change.
3. Keep every function the files define (the checker looks for them); fix them, do not delete them.
4. Run `python -m checks lab-16`.

## Expected result

The check prints `PASS lab-16`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-16
```

The reference answer is in `solutions/lab-16-capstone-cp1/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
