"""Lab 14 starter: a small risk map of endpoints.

Each endpoint is a dict with the keys method, path and the facts auth, writes, object_route, owner_filter, throttle and
verbose_errors (True or False; a missing key counts as False). Return a sorted list of "METHOD /path:CODE" (empty when fine).
  OPEN_WRITE       writes is True and auth is False
  NO_OWNER_FILTER  object_route is True, auth is True and owner_filter is False
  NO_THROTTLE      the path contains "login" or "token" and throttle is False
  VERBOSE_ERRORS   verbose_errors is True
"""


def risk_map(endpoints):
    found = set()
    # TODO: apply the four rules to every endpoint
    return sorted(found)
