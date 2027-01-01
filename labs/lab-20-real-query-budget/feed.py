"""Lab 20 starter: a query budget with the real Django ORM.

Models (real/dispatch/models.py): Courier(name), Order(ref, courier FK, status), Parcel(order FK related_name="parcels", label).

order_feed() -> list of {"ref": str, "courier": str, "parcels": [labels sorted]}, orders sorted by ref.
    Budget: at most 2 SQL statements for any number of orders (select_related for the courier, prefetch for parcels).
courier_load() -> list of (courier name, number of orders whose status is not "delivered"), sorted by name.
    Budget: exactly 1 SQL statement (annotate with a filtered Count).
"""

from dispatch.models import Courier, Order


def order_feed():
    feed = []
    for order in Order.objects.order_by("ref"):
        labels = sorted(p.label for p in order.parcels.all())
        feed.append(
            {"ref": order.ref, "courier": order.courier.name, "parcels": labels}
        )
    return feed


def courier_load():
    result = []
    for courier in Courier.objects.order_by("name"):
        result.append(
            (courier.name, courier.orders.exclude(status="delivered").count())
        )
    return result
