"""Lab 5 starter: one query instead of N+1 (offline sqlite3).

Tables: customers(id, name) and orders(id, customer_id, total_cents).
Return a list of tuples (order_id, customer_name, total_cents) sorted by order id.
Budget: exactly ONE SELECT statement in total. The starter is correct but sends 1 + N statements.
"""


def orders_with_customers(conn):
    out = []
    for order_id, customer_id, total in conn.execute("SELECT id, customer_id, total_cents FROM orders ORDER BY id").fetchall():
        name = conn.execute("SELECT name FROM customers WHERE id = ?", (customer_id,)).fetchone()[0]
        out.append((order_id, name, total))
    return out
