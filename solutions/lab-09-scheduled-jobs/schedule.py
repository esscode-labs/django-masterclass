"""Lab 9 reference solution."""


def decide(job, now):
    last = job["last_start"]
    if job["running"]:
        return "alert_stuck" if now - last > job["max_runtime"] else "skip_overlap"
    if last is None:
        return "run"
    if not job["last_ok"] and now - last >= job["retry_after"]:
        return "run"
    if now - last >= job["interval"]:
        return "run"
    return "wait"
