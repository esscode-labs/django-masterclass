"""Lab 21 starter: a real Celery task in eager mode (tasks run in-process; there is no broker and no worker).

Given: realproj.transport.send(ref) is a fake provider that can fail (raises TransportError);
       dispatch.models.ProcessedEvent(key unique) records that an event was handled.

notify_order(order_id)   a Celery task (shared_task, bind=True)
    - takes an id, never a model object
    - sends the order ref through transport.send exactly ONCE even if the same message is delivered twice
    - retries when the provider fails (self.retry with a growing countdown), max_retries between 1 and 10
    - has a soft_time_limit
    - does NOT poison itself: if every attempt fails, a later delivery must still be able to send
dispatch_order(order_id)
    - sets the order status to "dispatched" and starts notify_order ONLY after the transaction commits
"""

from celery import shared_task

from dispatch.models import Order
from realproj import transport


@shared_task
def notify_order(order_id):
    order = Order.objects.get(pk=order_id)
    transport.send(order.ref)


def dispatch_order(order_id):
    Order.objects.filter(pk=order_id).update(status="dispatched")
    notify_order.delay(order_id)
