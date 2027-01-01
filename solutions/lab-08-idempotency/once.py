"""Lab 8 reference solution."""

import sqlite3


def handle_once(conn, key, work):
    with conn:
        try:
            conn.execute("INSERT INTO processed (key) VALUES (?)", (key,))
        except sqlite3.IntegrityError:
            return "duplicate"
        work(conn)
    return "done"


def backoff(attempt, base, cap):
    return min(cap, base * 2**attempt)
