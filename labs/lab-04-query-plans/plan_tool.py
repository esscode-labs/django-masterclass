"""Lab 4 starter: read a query plan and pick an index (offline sqlite3 stands in for the real database).

plan_kind(conn, sql)
    Run "EXPLAIN QUERY PLAN " + sql. Each row is (id, parent, unused, detail). Return "index" when any detail
    starts with "SEARCH" (a lookup through an index), otherwise "scan".
pick_index(conn, sql, candidates)
    candidates is a list of (name, create_sql). For each one in order: create the index, measure plan_kind, drop
    the index again (DROP INDEX <name>). Return the name of the first candidate that made the plan "index",
    or None. The database must end with the same indexes it started with.
"""


def plan_kind(conn, sql):
    # TODO: EXPLAIN QUERY PLAN and look at the detail column
    return "scan"


def pick_index(conn, sql, candidates):
    # TODO: try each candidate, always drop it again
    return None
