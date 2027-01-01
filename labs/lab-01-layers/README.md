# Lab 1: Scan a project for layer breaks

Lesson 1 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-01/` (the expected answers are used only by the check).

1. Open `layer_scan.py` and read the three rules.
2. Fill `scan(files)`: `files` maps a path such as `dispatch/views.py` to its source text. Parse each source with the standard `ast` module.
3. Return a sorted list of strings shaped `path:CODE`; an empty list means no findings.
4. Run `python -m checks lab-01`.

## Expected result

The check prints `PASS lab-01`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-01
```

The reference answer is in `solutions/lab-01-layers/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
