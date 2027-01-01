# Lab 5: Cut a list from many queries to one

Lesson 5 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-05/` (the expected answers are used only by the check).

1. Open `orders_query.py`. The starter returns the right rows but asks one extra question per order: the classic N+1.
2. Rewrite `orders_with_customers(conn)` so it sends exactly one `SELECT` with a `JOIN` and returns `(order_id, customer_name, total_cents)` tuples sorted by order id.
3. The check counts the `SELECT` statements your function sends and fails when the count is above the budget of 1.
4. Run `python -m checks lab-05`.

## Expected result

The check prints `PASS lab-05`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-05
```

The reference answer is in `solutions/lab-05-n-plus-one/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
