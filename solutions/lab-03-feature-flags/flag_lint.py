"""Lab 3 reference solution."""


def lint(flags, today):
    found = set()
    for f in flags:
        name = f["name"]
        if not name.startswith(("enable_", "kill_")):
            found.add(f"{name}:BAD_NAME")
        if not f.get("owner"):
            found.add(f"{name}:NO_OWNER")
        if not f.get("permanent"):
            exp = f.get("expires_day")
            if exp is None:
                found.add(f"{name}:NO_EXPIRY")
            elif exp < today:
                found.add(f"{name}:EXPIRED")
    return sorted(found)
