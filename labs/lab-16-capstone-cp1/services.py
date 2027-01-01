"""Business actions. A service takes plain values and writes."""

from .models import Event, Shipment


def assign_courier(request, shipment, courier):
    shipment.courier = courier
    shipment.save()
    Event.objects.create(shipment=shipment, kind="assigned")


def search(term):
    return Shipment.objects.raw(f"SELECT * FROM dispatch_shipment WHERE ref LIKE '%{term}%'")
