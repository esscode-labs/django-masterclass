# Lab 10: Scan DRF serializers and viewsets

Lesson 10 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-10/` (the expected answers are used only by the check).

1. Open `drf_scan.py` and read the three rules.
2. Fill `scan(source)`: parse the text with `ast` and visit every class.
3. A class counts as a viewset when one of its base names ends with `ViewSet` or `APIView`.
4. Run `python -m checks lab-10`.

## Expected result

The check prints `PASS lab-10`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-10
```

The reference answer is in `solutions/lab-10-drf-scan/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
