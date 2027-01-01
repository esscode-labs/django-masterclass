"""Background work of Rookhill Dispatch (fictional)."""

from celery import shared_task
from django.db import transaction

from .models import Shipment


@shared_task
def send_label(shipment):
    return shipment.ref


def create_shipment(data):
    with transaction.atomic():
        s = Shipment.objects.create(**data)
        send_label.delay(s)
    return s
