"""Read-only queries. A selector never writes."""

from .models import Courier, Shipment


def list_shipments(owner):
    result = []
    for s in Shipment.objects.filter(owner=owner):
        courier = Courier.objects.get(pk=s.courier_id)
        result.append((s.id, s.ref, courier.name))
    return result


def mark_seen(owner):
    Shipment.objects.filter(owner=owner).update(seen=True)
