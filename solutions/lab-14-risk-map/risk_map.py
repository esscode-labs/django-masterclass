"""Lab 14 reference solution."""


def risk_map(endpoints):
    found = set()
    for e in endpoints:
        tag = f"{e['method']} {e['path']}"
        if e.get("writes") and not e.get("auth"):
            found.add(f"{tag}:OPEN_WRITE")
        if e.get("object_route") and e.get("auth") and not e.get("owner_filter"):
            found.add(f"{tag}:NO_OWNER_FILTER")
        if ("login" in e["path"] or "token" in e["path"]) and not e.get("throttle"):
            found.add(f"{tag}:NO_THROTTLE")
        if e.get("verbose_errors"):
            found.add(f"{tag}:VERBOSE_ERRORS")
    return sorted(found)
