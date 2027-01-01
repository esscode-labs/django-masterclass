"""Behaviour of reference solutions and starters beyond the fixtures."""

import sqlite3

from solutions_loader import load


def _stock():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE stock (sku TEXT PRIMARY KEY, qty INTEGER CHECK (qty >= 0))"
    )
    conn.executemany("INSERT INTO stock VALUES (?, ?)", [("A", 5), ("B", 0)])
    conn.commit()
    return conn


def test_a_failed_move_leaves_no_half_change():
    mod = load("lab-06-transactions", "stock.py")
    conn = _stock()
    assert mod.move_stock(conn, "A", "GONE", 2) is False
    assert dict(conn.execute("SELECT sku, qty FROM stock")) == {"A": 5, "B": 0}


def test_the_starter_move_really_loses_units():
    mod = load("lab-06-transactions", "stock.py", base="labs")
    conn = _stock()
    mod.move_stock(conn, "A", "GONE", 2)
    assert dict(conn.execute("SELECT sku, qty FROM stock"))["A"] == 3


def test_idempotent_handler_keeps_nothing_after_a_crash():
    mod = load("lab-08-idempotency", "once.py")
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE processed (key TEXT PRIMARY KEY)")

    def boom(c):
        raise RuntimeError("x")

    try:
        mod.handle_once(conn, "k", boom)
    except RuntimeError:
        pass
    assert conn.execute("SELECT COUNT(*) FROM processed").fetchone()[0] == 0
    assert mod.handle_once(conn, "k", lambda c: None) == "done"
    assert mod.handle_once(conn, "k", lambda c: None) == "duplicate"


def test_the_starter_n_plus_one_really_asks_many_times():
    mod = load("lab-05-n-plus-one", "orders_query.py", base="labs")
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)")
    conn.execute(
        "CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total_cents INTEGER)"
    )
    conn.executemany("INSERT INTO customers VALUES (?, ?)", [(1, "A"), (2, "B")])
    conn.executemany(
        "INSERT INTO orders VALUES (?, ?, ?)", [(i, 1 + i % 2, i) for i in range(1, 7)]
    )
    seen = []
    conn.set_trace_callback(seen.append)
    mod.orders_with_customers(conn)
    assert len([s for s in seen if s.upper().startswith("SELECT")]) == 7


def test_a_tampered_webhook_body_fails_and_timing_safe_compare_is_used():
    mod = load("lab-12-webhook-verify", "webhook.py")
    sig = mod.sign("whsec_demo_not_a_real_key", 1000, "{}")
    assert (
        mod.verify("whsec_demo_not_a_real_key", f"t=1000,v1={sig}", "{}", 1000, 300)
        == []
    )
    assert mod.verify(
        "whsec_demo_not_a_real_key", f"t=1000,v1={sig}", "{ }", 1000, 300
    ) == ["BAD_SIGNATURE"]
    assert "compare_digest" in mod.__loader__.get_source(mod.__name__)


def test_token_bucket_never_exceeds_burst():
    mod = load("lab-11-limits-etag", "limits.py")
    ok, b = mod.allow({"tokens": 5, "ts": 0}, 10**6, 1, 5)
    assert ok and b["tokens"] == 4
