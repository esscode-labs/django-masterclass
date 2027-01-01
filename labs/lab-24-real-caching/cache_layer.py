"""Lab 24 starter: a low-level cache with the real Django cache API (local-memory backend).

Models (real/dispatch/models.py): Courier(name), Order(courier FK related_name="orders").

courier_totals() -> list of (courier name, number of orders), sorted by name
    Cache the answer under the key TOTALS_KEY for 60 seconds: the first call runs 1 SQL statement, the next calls 0.
invalidate_totals()
    Delete that key (call it whenever an order is created or deleted).
refresh_with_lock(key, compute, timeout=60, lock_timeout=10) -> value
    A stampede guard. Take a lock with cache.add(lock_key, ...) (atomic: only ONE caller wins).
    - Winner: call compute(), cache.set(key, value, timeout), ALWAYS release the lock (even if compute raises), return value.
    - Loser: do NOT call compute(); return the stale value cache.get(key) (None when there is none).
"""

from django.core.cache import cache
from django.db.models import Count

from dispatch.models import Courier

TOTALS_KEY = "courier_totals:v1"


def courier_totals():
    rows = Courier.objects.annotate(total=Count("orders")).order_by("name")
    return [(c.name, c.total) for c in rows]


def invalidate_totals():
    pass


def refresh_with_lock(key, compute, timeout=60, lock_timeout=10):
    value = compute()
    cache.set(key, value, timeout)
    return value
