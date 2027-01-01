"""Lab 20 reference solution."""

from django.db.models import Count, Q

from dispatch.models import Courier, Order


def order_feed():
    orders = (
        Order.objects.select_related("courier")
        .prefetch_related("parcels")
        .order_by("ref")
    )
    return [
        {
            "ref": o.ref,
            "courier": o.courier.name,
            "parcels": sorted(p.label for p in o.parcels.all()),
        }
        for o in orders
    ]


def courier_load():
    rows = Courier.objects.annotate(
        open=Count("orders", filter=~Q(orders__status="delivered"))
    ).order_by("name")
    return [(c.name, c.open) for c in rows]
