# Lab 7: Scan a tasks file for risky tasks

Lesson 7 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-07/` (the expected answers are used only by the check).

1. Open `task_scan.py` and read the three rules.
2. Fill `scan(source)`: parse the text with `ast`; find functions with a `shared_task` or `task` decorator.
3. A `.delay(` or `.apply_async(` call inside `with transaction.atomic():` is the third rule.
4. Run `python -m checks lab-07`.

## Expected result

The check prints `PASS lab-07`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-07
```

The reference answer is in `solutions/lab-07-task-scan/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
