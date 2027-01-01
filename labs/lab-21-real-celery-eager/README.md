# Lab 21: A real Celery task in eager mode

Real-Django layer for lessons 7 and 8 of the course 'Django at Scale: Architecture, Queries, Tasks'. About 14 minutes. Run commands from the playground root. This lab runs **real Celery** (the pinned version) in eager mode: tasks run inside the test process, with retries, but without a broker or a worker.

## Task

Open `tasks.py`. The starter sends at once, takes no retries and trusts the message.

1. `notify_order(order_id)`: `shared_task(bind=True, max_retries=..., soft_time_limit=...)`. It takes an id. It records `ProcessedEvent(key=...)` so a repeated delivery sends nothing. On `TransportError` it retries with `self.retry(exc=exc, countdown=...)`.
2. The key and the send must live in one `transaction.atomic()` block. Otherwise a failed send leaves the key behind and the order can never be sent.
3. `dispatch_order(order_id)`: update the status, and queue the task with `transaction.on_commit`, never before the commit.
4. Run `python -m checks lab-21`.

## What this lab shows, and what it does not

Shown: your task code, its arguments, its retries, a real unique constraint, and the after-commit hook (captured by the pytest-django fixture). Not shown: a broker, a queue you can look at, prefetch, acknowledgement after a worker crash, or two workers racing. Eager mode cannot lose a message. Lesson 9 describes the drills that need Redis and a worker process.

## Expected result

The check prints `PASS lab-21`. A failing check names the test and gives a hint.

## Check yourself

```
python -m checks lab-21
```

The reference answer is in `solutions/lab-21-real-celery-eager/`: open it after you pass the check.
