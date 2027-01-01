"""Lab 6: atomic move and one-statement reservation (in-memory sqlite3)."""

import sqlite3

from .lib import need
from .vlib import call, fx, student_fn


def _db(rows):
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE stock (sku TEXT PRIMARY KEY, qty INTEGER CHECK (qty >= 0))")
    conn.executemany("INSERT INTO stock VALUES (?, ?)", rows)
    conn.commit()
    return conn


def _state(conn):
    return dict(conn.execute("SELECT sku, qty FROM stock").fetchall())


def check(d):
    data = fx("lab-06/scenarios.json")
    move = student_fn(d, "stock.py", "move_stock")
    reserve = student_fn(d, "stock.py", "reserve")
    for sc in data["moves"]:
        conn = _db(data["rows"])
        ok = call(move, conn, *sc["args"])
        need(ok is sc["ok"], f"move {sc['id']}: returned {ok!r}, expected {sc['ok']!r}",
             "return True only when both rows changed; catch the missing row and the IntegrityError")
        need(_state(conn) == sc["after"], f"move {sc['id']}: stock is {_state(conn)}, expected {sc['after']}",
             "put both UPDATE statements inside `with conn:` and raise when a row count is not 1, so a half move is rolled back")
    for sc in data["reserves"]:
        conn = _db(data["rows"])
        seen = []
        conn.set_trace_callback(lambda s: seen.append(s))
        results = [call(reserve, conn, sc["sku"], q) for q in sc["quantities"]]
        conn.set_trace_callback(None)
        need(results == sc["results"], f"reserve {sc['id']}: got {results}, expected {sc['results']}",
             "return rowcount == 1 from one conditional UPDATE")
        need(_state(conn) == sc["after"], f"reserve {sc['id']}: stock is {_state(conn)}, expected {sc['after']}",
             "the UPDATE must say AND qty >= ? so stock can never go below zero")
        need(not any(s.lstrip().upper().startswith("SELECT") for s in seen),
             f"reserve {sc['id']}: a SELECT was sent before the update",
             "read-then-write lets two requests see the same number; let the UPDATE decide")
