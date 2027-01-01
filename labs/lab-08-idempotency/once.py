"""Lab 8 starter: idempotent handling and a retry schedule (offline sqlite3).

Table: processed(key TEXT PRIMARY KEY).

handle_once(conn, key, work) -> "done" | "duplicate"
    Inside ONE `with conn:` block: INSERT the key (sqlite3.IntegrityError means it was seen: return "duplicate" and
    never call work), then call work(conn). If work raises, the transaction rolls back (the key is NOT kept) and the
    exception propagates, so a retry can run again. Otherwise return "done".
backoff(attempt, base, cap) -> int
    Seconds to wait before retry number `attempt` (0, 1, 2 ...): min(cap, base * 2 ** attempt).
"""

import sqlite3


def handle_once(conn, key, work):
    work(conn)
    return "done"


def backoff(attempt, base, cap):
    return base
