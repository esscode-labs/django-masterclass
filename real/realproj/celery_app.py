"""Celery in eager mode: tasks run in-process, no broker and no worker. Errors are kept in the result (result.failed(), result.result), not raised.

What this shows: your task code, its arguments, retries and time limits. What it does NOT show: a real broker,
a visible queue, prefetch, acknowledgement after a crash, or two workers running at once. Those need Redis or
RabbitMQ and a worker process (see the lesson on failure drills)."""

from celery import Celery

app = Celery("rookhill")
app.conf.update(
    task_always_eager=True,
    task_eager_propagates=False,  # errors are kept in the EagerResult, as a worker would record them
    broker_url="memory://",
    result_backend="cache+memory://",
)
