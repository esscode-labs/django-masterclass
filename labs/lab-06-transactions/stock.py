"""Lab 6 starter: atomic moves and one-statement reservations (offline sqlite3).

Table: stock(sku TEXT PRIMARY KEY, qty INTEGER CHECK (qty >= 0)).

move_stock(conn, sku_from, sku_to, qty) -> bool
    Subtract qty from sku_from and add it to sku_to inside ONE transaction (`with conn:` commits or rolls back).
    True when both rows changed. False, with no change at all, when a row is missing or the source would go below zero.
reserve(conn, sku, qty) -> bool
    Take qty units with ONE statement: UPDATE stock SET qty = qty - ? WHERE sku = ? AND qty >= ?
    Do not SELECT first (two requests could both see the same number). Return True when cursor.rowcount == 1.
"""

import sqlite3


def move_stock(conn, sku_from, sku_to, qty):
    conn.execute("UPDATE stock SET qty = qty - ? WHERE sku = ?", (qty, sku_from))
    conn.execute("UPDATE stock SET qty = qty + ? WHERE sku = ?", (qty, sku_to))
    return True


def reserve(conn, sku, qty):
    (have,) = conn.execute("SELECT qty FROM stock WHERE sku = ?", (sku,)).fetchone()
    if have < qty:
        return False
    conn.execute("UPDATE stock SET qty = ? WHERE sku = ?", (have - qty, sku))
    return True
