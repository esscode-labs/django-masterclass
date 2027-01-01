# Lab 19: Stock moves with the real Django ORM

Real-Django layer for lesson 6 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 12 minutes. Work in this folder; run commands from the playground root. Unlike labs 1 to 18, this lab runs **real Django** (the version pinned in `requirements.txt`) with an in-memory SQLite database and pytest-django in a child process.

## Task

Open `services.py`. The starter is the naive version of each function; its docstring lists the rules.

1. `reserve(sku, qty)`: one conditional `UPDATE` with `filter(...).update(qty=F("qty") - qty)`. No `SELECT` first.
2. `move_stock(src, dst, qty)`: both updates inside `transaction.atomic()`. If a row is missing or the source would go below zero (the table has a real `CHECK` constraint), nothing changes and the function returns `False`.
3. `adjust_locked(sku, delta)`: `select_for_update()` inside `transaction.atomic()`, a check, then the write. Raise `ValueError` for a negative result.
4. `restock_all(delta)`: every row, one statement.
5. Run `python -m checks lab-19`.

## What this lab shows, and what it does not

SQLite ignores `select_for_update()`: no lock is taken and nobody waits. The check therefore proves that your code asks for the lock **inside an atomic block** (the same condition PostgreSQL enforces with an error), not that two requests block each other. To see a real lock wait you need PostgreSQL and two connections: the lesson describes the drill.

## Expected result

The check prints `PASS lab-19`. A failing check names the test and gives a hint.

## Check yourself

```
python -m checks lab-19
```

The reference answer is in `solutions/lab-19-real-transactions/`: open it after you pass the check. The project used by the tests is in `real/` (models, a real migration, settings). Check the documentation of your Django version before you rely on any rule here.
