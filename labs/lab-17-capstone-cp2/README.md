# Lab 17: Capstone checkpoint 2: async, API and operations

Lesson 16 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 6 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

1. Open this folder: `tasks.py`, `api.py`, `webhooks.py` and `logs.py` are the second slice of Rookhill Dispatch. They are text to read and edit; nothing here runs.
2. Fix the findings of the starter: a task with an object parameter and no time limits, a task queued inside a transaction, a serializer that exposes all fields, a viewset with no permissions and an unscoped queryset, a webhook that trusts every caller and handles repeats, and a log line that prints a token.
3. Keep every function and class the files define; fix them, do not delete them.
4. Run `python -m checks lab-17`.

## Expected result

The check prints `PASS lab-17`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-17
```

The reference answer is in `solutions/lab-17-capstone-cp2/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
