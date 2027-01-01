"""Behaviour tests for lab 20: query budgets with the real ORM."""

import pytest
from django.db import connection
from django.test.utils import CaptureQueriesContext
from realproj.labload import load

from dispatch.models import Courier, Order, Parcel


@pytest.fixture
def svc():
    return load("feed.py")


@pytest.fixture
def world(db):
    couriers = [Courier.objects.create(name=n) for n in ("Anna", "Boris", "Clara")]
    for i in range(30):
        order = Order.objects.create(
            ref=f"R{i:03d}",
            courier=couriers[i % 3],
            status="delivered" if i % 5 == 0 else "new",
        )
        Parcel.objects.create(order=order, label=f"P{i}b")
        Parcel.objects.create(order=order, label=f"P{i}a")


def test_order_feed_is_correct(svc, world):
    feed = svc.order_feed()
    assert len(feed) == 30
    assert feed[0] == {"ref": "R000", "courier": "Anna", "parcels": ["P0a", "P0b"]}
    assert feed[4] == {"ref": "R004", "courier": "Boris", "parcels": ["P4a", "P4b"]}


def test_order_feed_stays_within_two_queries(svc, world):
    with CaptureQueriesContext(connection) as ctx:
        svc.order_feed()
    assert len(ctx.captured_queries) <= 2, (
        f"{len(ctx.captured_queries)} queries for 30 orders: a query per row is the N+1 shape"
    )


def test_courier_load_is_one_query_and_correct(svc, world):
    with CaptureQueriesContext(connection) as ctx:
        result = svc.courier_load()
    assert result == [("Anna", 8), ("Boris", 8), ("Clara", 8)], result
    assert len(ctx.captured_queries) == 1, (
        f"{len(ctx.captured_queries)} queries; annotate a filtered Count instead"
    )
