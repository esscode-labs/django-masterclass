# Lab 18: Capstone score: three grades

Lesson 16 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 2 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

1. This lab has no starter file. It grades the work you did in labs 16 and 17.
2. Run `python -m checks lab-18`. It prints three scores out of 100: architecture, data and async, and API and operations.
3. Every finding still open lowers a score and is named with a hint. The goal is 100, 100, 100.
4. The scores are a course score of fifteen rules, not a security audit of a real project.

## Expected result

The check prints `PASS lab-18`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-18
```

The reference answer is in `solutions/lab-18-capstone-score/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
