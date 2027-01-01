# Lab 20: A query budget with the real ORM

Real-Django layer for lesson 5 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 10 minutes. Run commands from the playground root. This lab runs **real Django** with an in-memory SQLite database and pytest-django in a child process.

## Task

Open `feed.py`. The starter works but costs a query per row.

1. `order_feed()`: the same result in at most 2 SQL statements for any number of orders (`select_related` for the courier, `prefetch_related` for the parcels).
2. `courier_load()`: the number of not-delivered orders per courier in exactly 1 statement (`annotate` with a filtered `Count`).
3. Run `python -m checks lab-20`.

## What this lab shows, and what it does not

The test counts real statements with `CaptureQueriesContext`, so it catches N+1 exactly as your own query-budget test would. It does not read a PostgreSQL plan: row counts here are tiny, so it says nothing about indexes or timing.

## Expected result

The check prints `PASS lab-20`. A failing check names the test and gives a hint.

## Check yourself

```
python -m checks lab-20
```

The reference answer is in `solutions/lab-20-real-query-budget/`: open it after you pass the check.
