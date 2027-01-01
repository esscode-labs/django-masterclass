"""Lab 4 reference solution."""


def plan_kind(conn, sql):
    rows = conn.execute("EXPLAIN QUERY PLAN " + sql).fetchall()
    return "index" if any(str(r[3]).startswith("SEARCH") for r in rows) else "scan"


def pick_index(conn, sql, candidates):
    for name, create_sql in candidates:
        conn.execute(create_sql)
        try:
            kind = plan_kind(conn, sql)
        finally:
            conn.execute(f"DROP INDEX {name}")
        if kind == "index":
            return name
    return None
