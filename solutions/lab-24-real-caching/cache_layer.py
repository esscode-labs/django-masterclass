"""Lab 24 reference solution."""

from django.core.cache import cache
from django.db.models import Count

from dispatch.models import Courier

TOTALS_KEY = "courier_totals:v1"


def courier_totals():
    def compute():
        rows = Courier.objects.annotate(total=Count("orders")).order_by("name")
        return [(c.name, c.total) for c in rows]

    return cache.get_or_set(TOTALS_KEY, compute, 60)


def invalidate_totals():
    cache.delete(TOTALS_KEY)


def refresh_with_lock(key, compute, timeout=60, lock_timeout=10):
    lock_key = f"lock:{key}"
    if not cache.add(lock_key, "1", lock_timeout):
        return cache.get(key)
    try:
        value = compute()
        cache.set(key, value, timeout)
        return value
    finally:
        cache.delete(lock_key)
