"""Lab 5: one query instead of N+1 (in-memory sqlite3, statement counter)."""

import sqlite3

from .lib import need
from .vlib import call, fx, student_fn


def _db(data):
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)")
    conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total_cents INTEGER)")
    conn.executemany("INSERT INTO customers VALUES (?, ?)", data["customers"])
    conn.executemany("INSERT INTO orders VALUES (?, ?, ?)", data["orders"])
    conn.commit()
    return conn


def check(d):
    data = fx("lab-05/scenarios.json")
    fn = student_fn(d, "orders_query.py", "orders_with_customers")
    for sc in data["cases"]:
        conn = _db(sc)
        seen = []
        conn.set_trace_callback(lambda s: seen.append(s))
        got = call(fn, conn)
        conn.set_trace_callback(None)
        want = [tuple(r) for r in sc["expected"]]
        need([tuple(r) for r in got] == want, f"case {sc['id']}: got {got}, expected {want}",
             "return (order_id, customer_name, total_cents) tuples sorted by order id")
        selects = [s for s in seen if s.lstrip().upper().startswith("SELECT")]
        need(len(selects) <= sc["budget"], f"case {sc['id']}: {len(selects)} SELECT statements, budget {sc['budget']}",
             "join customers to orders in one SELECT instead of asking for each customer inside a loop")
