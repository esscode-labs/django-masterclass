"""Behaviour tests for lab 24: the real Django cache API (local-memory backend) and a stampede guard."""

import pytest
from django.core.cache import cache
from django.db import connection
from django.test.utils import CaptureQueriesContext
from realproj.labload import load

from dispatch.models import Courier, Order


@pytest.fixture(autouse=True)
def _clean_cache():
    cache.clear()
    yield
    cache.clear()


@pytest.fixture
def svc():
    return load("cache_layer.py")


@pytest.fixture
def world(db):
    a = Courier.objects.create(name="Anna")
    b = Courier.objects.create(name="Boris")
    for i in range(3):
        Order.objects.create(ref=f"A{i}", courier=a)
    Order.objects.create(ref="B0", courier=b)
    return a, b


def test_second_call_costs_no_query(svc, world):
    with CaptureQueriesContext(connection) as first:
        assert svc.courier_totals() == [("Anna", 3), ("Boris", 1)]
    assert len(first.captured_queries) == 1
    with CaptureQueriesContext(connection) as second:
        assert svc.courier_totals() == [("Anna", 3), ("Boris", 1)]
    assert len(second.captured_queries) == 0, (
        "the second call hit the database: nothing was cached"
    )


def test_invalidate_forces_a_fresh_read(svc, world):
    a, _ = world
    assert svc.courier_totals()[0] == ("Anna", 3)
    Order.objects.create(ref="A9", courier=a)
    assert svc.courier_totals()[0] == ("Anna", 3), (
        "the cache should still hold the old answer until it is invalidated"
    )
    svc.invalidate_totals()
    assert svc.courier_totals()[0] == ("Anna", 4)


def test_lock_loser_serves_stale_and_does_not_compute(svc):
    cache.set("report", "old", 60)
    cache.set("lock:report", "1", 10)
    calls = []
    assert svc.refresh_with_lock("report", lambda: calls.append(1) or "new") == "old"
    assert calls == [], "the caller that lost the lock must not run the expensive work"


def test_lock_winner_computes_once_and_releases(svc):
    calls = []
    assert svc.refresh_with_lock("report", lambda: calls.append(1) or "new") == "new"
    assert calls == [1]
    assert cache.get("report") == "new"
    assert cache.get("lock:report") is None, "the lock was not released"


def test_lock_is_released_when_compute_fails(svc):
    def boom():
        raise RuntimeError("database down")

    with pytest.raises(RuntimeError):
        svc.refresh_with_lock("report", boom)
    assert cache.get("lock:report") is None, (
        "a failed refresh left the lock behind: nobody can refresh until it expires"
    )
