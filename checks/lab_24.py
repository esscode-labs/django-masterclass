"""Lab 24: a low-level cache with the real Django cache API and a stampede guard."""

from .real import check_lab

HINTS = {
    "test_second_call_costs_no_query": "cache.get_or_set(TOTALS_KEY, compute, 60) where compute() runs the annotate query and returns the list",
    "test_invalidate_forces_a_fresh_read": "invalidate_totals(): cache.delete(TOTALS_KEY)",
    "test_lock_loser_serves_stale_and_does_not_compute": "if not cache.add(lock_key, '1', lock_timeout): return cache.get(key). add() sets only when the key is absent",
    "test_lock_winner_computes_once_and_releases": "after compute() and cache.set(key, value, timeout), delete the lock key",
    "test_lock_is_released_when_compute_fails": "put compute, set and return inside try: and delete the lock key in finally:",
}


def check(d):
    check_lab(d, "test_lab_24.py", HINTS)
