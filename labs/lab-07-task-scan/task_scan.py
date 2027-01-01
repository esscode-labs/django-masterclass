"""Lab 7 starter: scan a tasks.py (source text) for risky background tasks.

A task is a function whose decorator is `shared_task` or `task`, as a Name, an Attribute (`app.task`) or a Call of those.
Return a sorted list of "function:CODE" strings (empty when fine).
  TASK_TAKES_OBJECT  a task has a parameter named instance, obj, request, user or shipment (send an id, not an object)
  NO_TIME_LIMIT      a task decorator is bare or a call without a keyword time_limit or soft_time_limit
  DELAY_IN_ATOMIC    a function (task or not) calls `.delay(` or `.apply_async(` inside `with transaction.atomic():` (or `atomic()`)
                     (the code names the function that contains the with block; a call inside a lambda or an inner function, such as
                     transaction.on_commit(lambda: task.delay(...)), is fine)
"""

import ast


def scan(source):
    found = set()
    # TODO: walk the functions and apply the three rules
    return sorted(found)
