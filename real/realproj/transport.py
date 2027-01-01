"""A fake delivery channel with a switch to make it fail: stands in for an email or SMS provider."""

SENT = []
calls = 0
_fail_next = 0


class TransportError(Exception):
    pass


def reset():
    global calls, _fail_next
    SENT.clear()
    calls = 0
    _fail_next = 0


def fail_next(n):
    global _fail_next
    _fail_next = n


def send(ref):
    global calls, _fail_next
    calls += 1
    if _fail_next > 0:
        _fail_next -= 1
        raise TransportError("provider unavailable")
    SENT.append(ref)
