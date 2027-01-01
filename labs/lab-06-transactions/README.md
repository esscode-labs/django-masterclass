# Lab 6: Move and reserve stock without losing units

Lesson 6 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to a server or a network, and Django itself is not needed.

## Task

Fixture: `data/fixtures/dj/lab-06/` (the expected answers are used only by the check).

1. Open `stock.py`. The table `stock(sku, qty)` has a `CHECK (qty >= 0)` rule, so an update that goes below zero raises `sqlite3.IntegrityError`.
2. Fill `move_stock(conn, sku_from, sku_to, qty)`: both updates happen inside one `with conn:` block; if the destination does not exist or the source would go below zero, nothing changes and the function returns `False`.
3. Fill `reserve(conn, sku, qty)`: one conditional `UPDATE ... WHERE qty >= ?`, no `SELECT` first, and return whether a row changed (`rowcount`).
4. Run `python -m checks lab-06`.

## Expected result

The check prints `PASS lab-06`. A failing check names what differs and gives a hint.

## Check yourself

```
python -m checks lab-06
```

The reference answer is in `solutions/lab-06-transactions/`: open it after you pass the check. Every rule here is a course rule that you can test; check the documentation of your Django, DRF and Celery versions before you rely on it.
