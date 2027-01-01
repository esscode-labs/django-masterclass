"""Behaviour tests for lab 22: a real DRF viewset driven through the test client."""

import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from dispatch.models import Courier, Order

pytestmark = pytest.mark.django_db


@pytest.fixture
def world():
    User = get_user_model()
    ua = User.objects.create_user("anna", password="x")
    ub = User.objects.create_user("boris", password="x")
    a = Courier.objects.create(name="Anna", user=ua)
    b = Courier.objects.create(name="Boris", user=ub)
    for i in range(150):
        Order.objects.create(ref=f"A{i:03d}", courier=a, internal_note="call first")
    mine_b = Order.objects.create(ref="B001", courier=b)
    return {"ua": ua, "ub": ub, "a": a, "b": b, "b_order": mine_b}


def client_for(user=None):
    c = APIClient()
    if user is not None:
        c.force_authenticate(user)
    return c


def test_anonymous_is_refused(world):
    assert client_for().get("/api/orders/").status_code in (401, 403)


def test_list_is_scoped_and_has_explicit_fields(world):
    response = client_for(world["ub"]).get("/api/orders/")
    assert response.status_code == 200
    rows = response.json()["results"]
    assert [r["ref"] for r in rows] == ["B001"], (
        "a courier must see only their own orders"
    )
    assert set(rows[0]) == {"id", "ref", "status"}, (
        f"fields are {sorted(rows[0])}; list them explicitly"
    )


def test_someone_elses_order_is_a_404(world):
    response = client_for(world["ua"]).get(f"/api/orders/{world['b_order'].id}/")
    assert response.status_code == 404


def test_create_sets_the_courier_on_the_server(world):
    payload = {
        "ref": "N1",
        "status": "delivered",
        "courier": world["b"].id,
        "internal_note": "x",
    }
    response = client_for(world["ua"]).post("/api/orders/", payload, format="json")
    assert response.status_code == 201, response.content
    created = Order.objects.get(ref="N1")
    assert created.courier_id == world["a"].id, "the courier came from the request body"
    assert created.status == "new", "status must be read-only through the API"
    assert created.internal_note == ""


def test_page_size_is_capped(world):
    c = client_for(world["ua"])
    assert len(c.get("/api/orders/?page_size=50").json()["results"]) == 50
    assert len(c.get("/api/orders/?page_size=1000").json()["results"]) == 100


def test_list_stays_within_three_queries(world, django_assert_max_num_queries):
    with django_assert_max_num_queries(3):
        assert client_for(world["ua"]).get("/api/orders/").status_code == 200
