"""Lab 21 reference solution."""

from celery import shared_task
from django.db import IntegrityError, transaction

from dispatch.models import Order, ProcessedEvent
from realproj import transport


@shared_task(bind=True, max_retries=4, soft_time_limit=30)
def notify_order(self, order_id):
    order = Order.objects.get(pk=order_id)
    try:
        # the key and the send live in one transaction: a failed send rolls the key back, so a retry can send
        with transaction.atomic():
            ProcessedEvent.objects.create(key=f"notify:{order_id}")
            transport.send(order.ref)
    except IntegrityError:
        return "duplicate"
    except transport.TransportError as exc:
        raise self.retry(exc=exc, countdown=2**self.request.retries)
    return "sent"


def dispatch_order(order_id):
    with transaction.atomic():
        Order.objects.filter(pk=order_id).update(status="dispatched")
        transaction.on_commit(lambda: notify_order.delay(order_id))
