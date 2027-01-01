"""Business actions. A service takes plain values and writes."""

from django.db import transaction

from .models import Event, Shipment


def assign_courier(user, shipment, courier):
    with transaction.atomic():
        shipment.courier = courier
        shipment.save()
        Event.objects.create(shipment=shipment, kind="assigned")


def mark_seen(owner):
    Shipment.objects.filter(owner=owner).update(seen=True)


def search(term):
    return Shipment.objects.raw("SELECT * FROM dispatch_shipment WHERE ref LIKE %s", ["%" + term + "%"])
