# Lab 9: Decide what a scheduled job should do now

Lesson 9 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-09/` (the expected answers are used only by the check).

1. Open `schedule.py` and read the five answers a job can get.
2. Fill `decide(job, now)` so each scenario gets the right word. Order matters: check for a running job first.
3. Think about the failure drills of the lesson: a stuck job, an overlap, a failed run that should retry sooner than the full interval.
4. Run `python -m checks lab-09`.

## Expected result

The check prints `PASS lab-09`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-09
```

The reference answer is in `solutions/lab-09-scheduled-jobs/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
