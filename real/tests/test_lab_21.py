"""Behaviour tests for lab 21: a real Celery task, eager mode, real retries and a real unique constraint.

In eager mode apply() returns an EagerResult after the retries have run in-process; a failure is read from
result.failed() and result.result (task_eager_propagates is off in realproj/celery_app.py)."""

import pytest
from celery.exceptions import MaxRetriesExceededError
from realproj import transport
from realproj.labload import load

from dispatch.models import Courier, Order


@pytest.fixture
def svc():
    return load("tasks.py")


@pytest.fixture
def order(db):
    courier = Courier.objects.create(name="Anna")
    return Order.objects.create(ref="R1", courier=courier)


def test_dispatch_starts_the_task_only_after_commit(
    svc, order, django_capture_on_commit_callbacks
):
    with django_capture_on_commit_callbacks(execute=False) as callbacks:
        svc.dispatch_order(order.id)
    assert transport.SENT == [], "the message was sent before the transaction committed"
    assert len(callbacks) == 1, "expected exactly one transaction.on_commit callback"
    for callback in callbacks:
        callback()
    assert transport.SENT == ["R1"]
    order.refresh_from_db()
    assert order.status == "dispatched"


def test_a_repeated_delivery_sends_once(svc, order):
    svc.notify_order.apply(args=[order.id], throw=False)
    svc.notify_order.apply(args=[order.id], throw=False)
    assert transport.SENT == ["R1"], f"duplicate delivery sent {transport.SENT}"


def test_a_flaky_provider_is_retried(svc, order):
    transport.fail_next(2)
    result = svc.notify_order.apply(args=[order.id], throw=False)
    assert result.successful(), f"task ended as {result.state}: {result.result!r}"
    assert transport.SENT == ["R1"]
    assert transport.calls == 3, (
        f"{transport.calls} provider calls; expected 2 failures and 1 success"
    )


def test_a_failed_run_does_not_poison_a_later_delivery(svc, order):
    transport.fail_next(50)
    result = svc.notify_order.apply(args=[order.id], throw=False)
    assert result.failed(), (
        "every provider call failed; the task cannot end as a success"
    )
    assert isinstance(
        result.result, (transport.TransportError, MaxRetriesExceededError)
    ), repr(result.result)
    assert transport.SENT == []
    transport.fail_next(0)
    svc.notify_order.apply(args=[order.id], throw=False)
    assert transport.SENT == ["R1"], (
        "the idempotency key was saved before the send succeeded: the order is stuck"
    )


def test_task_declares_its_limits(svc):
    task = svc.notify_order
    assert task.max_retries is not None and 1 <= task.max_retries <= 10, (
        f"max_retries is {task.max_retries}"
    )
    assert task.soft_time_limit, (
        "set soft_time_limit so a hung provider cannot hold a worker forever"
    )
