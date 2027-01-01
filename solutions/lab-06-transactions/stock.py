"""Lab 6 reference solution."""

import sqlite3


def move_stock(conn, sku_from, sku_to, qty):
    try:
        with conn:
            cur = conn.execute("UPDATE stock SET qty = qty - ? WHERE sku = ?", (qty, sku_from))
            if cur.rowcount != 1:
                raise LookupError(sku_from)
            cur = conn.execute("UPDATE stock SET qty = qty + ? WHERE sku = ?", (qty, sku_to))
            if cur.rowcount != 1:
                raise LookupError(sku_to)
    except (LookupError, sqlite3.IntegrityError):
        return False
    return True


def reserve(conn, sku, qty):
    with conn:
        cur = conn.execute("UPDATE stock SET qty = qty - ? WHERE sku = ? AND qty >= ?", (qty, sku, qty))
    return cur.rowcount == 1
