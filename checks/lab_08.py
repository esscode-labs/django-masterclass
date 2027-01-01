"""Lab 8: idempotent handling and a backoff schedule (in-memory sqlite3)."""

import sqlite3

from .lib import Fail, need
from .vlib import call, fx, student_fn


def _db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE processed (key TEXT PRIMARY KEY)")
    conn.execute("CREATE TABLE effects (n INTEGER)")
    conn.commit()
    return conn


def _effects(conn):
    return conn.execute("SELECT COUNT(*) FROM effects").fetchone()[0]


def check(d):
    data = fx("lab-08/scenarios.json")
    once = student_fn(d, "once.py", "handle_once")
    back = student_fn(d, "once.py", "backoff")
    for sc in data["flows"]:
        conn = _db()
        state = {"fail": sc.get("fail_first", False)}

        def work(c):
            c.execute("INSERT INTO effects VALUES (1)")
            if state["fail"]:
                state["fail"] = False
                raise RuntimeError("simulated crash")

        results = []
        for key in sc["keys"]:
            try:
                results.append(once(conn, key, work))
            except RuntimeError as exc:
                if str(exc) != "simulated crash":
                    raise Fail(f"handle_once() raised {exc}", "only the simulated crash may escape")
                results.append("error")
            except Exception as exc:
                raise Fail(f"handle_once() raised {type(exc).__name__}: {exc}", "catch only sqlite3.IntegrityError around the INSERT of the key")
        need(results == sc["results"], f"flow {sc['id']}: got {results}, expected {sc['results']}",
             "a repeated key returns 'duplicate'; a crash re-raises; the retry with the same key runs again")
        need(_effects(conn) == sc["effects"], f"flow {sc['id']}: {_effects(conn)} effects, expected {sc['effects']}",
             "insert the key and run the work in one `with conn:` so a crash undoes both and a duplicate never repeats the work")
    for sc in data["backoff"]:
        got = call(back, *sc["args"])
        need(got == sc["expected"], f"backoff {sc['args']}: got {got}, expected {sc['expected']}",
             "min(cap, base * 2 ** attempt)")
