"""Lab 4: read a query plan and pick an index (in-memory sqlite3, offline)."""

import sqlite3

from .lib import need
from .vlib import call, fx, student_fn


def _db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE shipments (id INTEGER PRIMARY KEY, courier_id INTEGER, status TEXT, created INTEGER)")
    rows = [(i, i % 20, ("late", "ok", "open")[i % 3], i) for i in range(1, 301)]
    conn.executemany("INSERT INTO shipments VALUES (?, ?, ?, ?)", rows)
    conn.commit()
    return conn


def _indexes(conn):
    return sorted(r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type = 'index'"))


def check(d):
    data = fx("lab-04/scenarios.json")
    kind = student_fn(d, "plan_tool.py", "plan_kind")
    pick = student_fn(d, "plan_tool.py", "pick_index")
    for sc in data["kinds"]:
        conn = _db()
        for stmt in sc.get("setup", []):
            conn.execute(stmt)
        got = call(kind, conn, sc["sql"])
        need(got == sc["expected"], f"plan {sc['id']}: got {got!r}, expected {sc['expected']!r}",
             "the plan is a lookup when a detail line starts with SEARCH; a line starting with SCAN reads every row")
    for sc in data["picks"]:
        conn = _db()
        before = _indexes(conn)
        got = call(pick, conn, sc["sql"], [tuple(c) for c in sc["candidates"]])
        need(got == sc["expected"], f"pick {sc['id']}: got {got!r}, expected {sc['expected']!r}",
             "a function wrapped around the column (lower(status)) stops an index on that column from helping")
        need(_indexes(conn) == before, f"pick {sc['id']}: the experiment left an index behind",
             "run DROP INDEX <name> after measuring, even when the index did not help")
