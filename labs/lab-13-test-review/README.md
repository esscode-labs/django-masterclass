# Lab 13: Review a test file for weak tests

Lesson 13 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-13/` (the expected answers are used only by the check).

1. Open `test_review.py` and read the four rules.
2. Fill `review(source)`: parse the text with `ast`; only functions whose name starts with `test_` count.
3. Return a sorted list of `test_name:CODE` strings.
4. Run `python -m checks lab-13`.

## Expected result

The check prints `PASS lab-13`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-13
```

The reference answer is in `solutions/lab-13-test-review/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
