# Lab 2: Audit services and selectors

Lesson 2 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-02/` (the expected answers are used only by the check).

1. Open `service_audit.py` and read the three rules.
2. Fill `audit(files)`: `files` maps `selectors.py` and `services.py` (with any folder prefix) to source text.
3. Count the write calls inside each function with `ast.walk`; a `with transaction.atomic():` block or an `@transaction.atomic` decorator makes a function safe.
4. Run `python -m checks lab-02`.

## Expected result

The check prints `PASS lab-02`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-02
```

The reference answer is in `solutions/lab-02-services-selectors/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
