"""Read-only queries. A selector never writes."""

from .models import Shipment


def list_shipments(owner):
    rows = Shipment.objects.filter(owner=owner).select_related("courier")
    return [(s.id, s.ref, s.courier.name if s.courier else "") for s in rows]
