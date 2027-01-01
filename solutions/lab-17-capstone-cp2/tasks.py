"""Background work of Rookhill Dispatch (fictional)."""

from celery import shared_task
from django.db import transaction

from .models import Shipment


@shared_task(soft_time_limit=30, time_limit=60)
def send_label(shipment_id):
    return shipment_id


def create_shipment(data):
    with transaction.atomic():
        s = Shipment.objects.create(**data)
        transaction.on_commit(lambda: send_label.delay(s.id))
    return s
