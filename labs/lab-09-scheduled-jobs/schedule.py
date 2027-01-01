"""Lab 9 starter: decide what a scheduled job does at time `now` (all numbers are seconds).

job keys: interval, retry_after, last_start (None = never ran), last_ok (True/False), running (True/False), max_runtime.
Return exactly one of these words:
  "alert_stuck"    running is True and now - last_start is greater than max_runtime
  "skip_overlap"   running is True (and not stuck): never start a second copy
  "run"            the job never ran; OR last_ok is False and now - last_start >= retry_after;
                   OR now - last_start >= interval
  "wait"           anything else
Check the rules in this order: running first, then never ran, then a failed last run, then the interval.
"""


def decide(job, now):
    return "wait"
