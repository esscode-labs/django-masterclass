"""Lab 21: a real Celery task (eager mode): after-commit start, idempotency, retries."""

from .real import check_lab

HINTS = {
    "test_dispatch_starts_the_task_only_after_commit": "inside transaction.atomic(): update the row, then transaction.on_commit(lambda: notify_order.delay(order_id))",
    "test_a_repeated_delivery_sends_once": "create ProcessedEvent(key=f'notify:{order_id}') first; a second create raises IntegrityError: catch it and return",
    "test_a_flaky_provider_is_retried": "@shared_task(bind=True, max_retries=4) and `raise self.retry(exc=exc, countdown=2 ** self.request.retries)` on TransportError",
    "test_a_failed_run_does_not_poison_a_later_delivery": "put the ProcessedEvent create and the transport.send in ONE transaction.atomic(): a failed send rolls the key back",
    "test_task_declares_its_limits": "add max_retries=4 and soft_time_limit=30 to the @shared_task arguments",
}


def check(d):
    check_lab(d, "test_lab_21.py", HINTS)
