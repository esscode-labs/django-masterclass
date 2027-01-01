# Lab 4: Read a query plan and pick an index

Lesson 4 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-04/` (the expected answers are used only by the check).

1. Open `plan_tool.py` and read the two functions. The lab uses an in-memory `sqlite3` database because it needs no server; PostgreSQL prints plans in another format, so check its documentation.
2. Fill `plan_kind(conn, sql)`: run `EXPLAIN QUERY PLAN` and return `index` when a plan line starts with `SEARCH`, otherwise `scan`.
3. Fill `pick_index(conn, sql, candidates)`: try each `(name, create_sql)` candidate, return the name of the first one that turns the plan into `index`, and return `None` when none helps. An experiment must leave no index behind.
4. Run `python -m checks lab-04`.

## Expected result

The check prints `PASS lab-04`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-04
```

The reference answer is in `solutions/lab-04-query-plans/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
