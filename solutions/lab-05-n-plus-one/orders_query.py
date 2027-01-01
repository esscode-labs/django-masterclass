"""Lab 5 reference solution."""


def orders_with_customers(conn):
    rows = conn.execute(
        "SELECT o.id, c.name, o.total_cents FROM orders o JOIN customers c ON c.id = o.customer_id ORDER BY o.id"
    ).fetchall()
    return [tuple(r) for r in rows]
