# Lab 3: Lint a feature flag registry

Lesson 3 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-03/` (the expected answers are used only by the check).

1. Open `flag_lint.py` and read the four rules.
2. Fill `lint(flags, today)`: `flags` is a list of dictionaries; `today` is a day number.
3. Return a sorted list of `name:CODE` strings. A flag with `permanent` set to true needs no expiry.
4. Run `python -m checks lab-03`.

## Expected result

The check prints `PASS lab-03`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-03
```

The reference answer is in `solutions/lab-03-feature-flags/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
