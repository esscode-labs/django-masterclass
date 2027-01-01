"""Behaviour tests for lab 19: real Django ORM, in-memory SQLite. The student file is loaded from LAB_DIR."""

import pytest
from django.db import connection
from django.db.models.sql.compiler import SQLCompiler
from django.test.utils import CaptureQueriesContext
from realproj.labload import load

from dispatch.models import Stock


@pytest.fixture
def svc():
    return load("services.py")


def qty(sku):
    return Stock.objects.get(sku=sku).qty


@pytest.mark.django_db
def test_reserve_is_one_conditional_update(svc):
    Stock.objects.create(sku="A1", qty=5)
    with CaptureQueriesContext(connection) as ctx:
        assert svc.reserve("A1", 3) is True
    selects = [
        q["sql"]
        for q in ctx.captured_queries
        if q["sql"].lstrip().upper().startswith("SELECT")
    ]
    assert not selects, f"a SELECT ran before the write: {selects[0][:80]}"
    assert qty("A1") == 2
    assert svc.reserve("A1", 3) is False
    assert qty("A1") == 2
    assert svc.reserve("NOPE", 1) is False


@pytest.mark.django_db
def test_move_stock_is_all_or_nothing(svc):
    Stock.objects.create(sku="A1", qty=5)
    Stock.objects.create(sku="B1", qty=1)
    assert svc.move_stock("A1", "B1", 3) is True
    assert (qty("A1"), qty("B1")) == (2, 4)
    assert svc.move_stock("A1", "NOPE", 1) is False
    assert qty("A1") == 2, (
        "the source row changed although the destination is missing: no rollback"
    )
    assert svc.move_stock("A1", "B1", 99) is False
    assert (qty("A1"), qty("B1")) == (2, 4)


@pytest.mark.django_db(transaction=True)
def test_adjust_locked_locks_inside_atomic(svc, monkeypatch):
    Stock.objects.create(sku="A1", qty=5)
    seen = []
    original = SQLCompiler.execute_sql

    def spy(self, *args, **kwargs):
        if self.query.select_for_update:
            seen.append(connection.in_atomic_block)
        return original(self, *args, **kwargs)

    monkeypatch.setattr(SQLCompiler, "execute_sql", spy)
    assert svc.adjust_locked("A1", -2) == 3
    assert seen, "no select_for_update() query ran"
    assert all(seen), (
        "select_for_update() ran outside transaction.atomic(): the lock would be released at once"
    )
    with pytest.raises(ValueError):
        svc.adjust_locked("A1", -99)
    assert qty("A1") == 3


@pytest.mark.django_db
def test_restock_all_is_one_statement(svc):
    for i in range(20):
        Stock.objects.create(sku=f"S{i}", qty=i)
    with CaptureQueriesContext(connection) as ctx:
        assert svc.restock_all(10) == 20
    assert len(ctx.captured_queries) == 1, (
        f"{len(ctx.captured_queries)} statements for 20 rows; expected 1"
    )
    assert qty("S0") == 10 and qty("S19") == 29
