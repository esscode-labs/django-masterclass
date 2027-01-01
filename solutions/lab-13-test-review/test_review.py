"""Lab 13 reference solution."""

import ast

NET = {"get", "post", "urlopen"}
RANDOM = {"random", "randint", "choice", "shuffle"}


def review(source):
    found = set()
    for fn in ast.walk(ast.parse(source)):
        if not (isinstance(fn, ast.FunctionDef) and fn.name.startswith("test_")):
            continue
        nodes = list(ast.walk(fn))
        has_assert = any(isinstance(n, ast.Assert) for n in nodes)
        has_raises = any(
            isinstance(n, ast.With)
            and any(isinstance(i.context_expr, ast.Call) and getattr(i.context_expr.func, "attr", "") == "raises" for i in n.items)
            for n in nodes
        )
        if not (has_assert or has_raises):
            found.add(f"{fn.name}:NO_ASSERT")
        for n in nodes:
            if not isinstance(n, ast.Call):
                continue
            f = n.func
            owner = getattr(getattr(f, "value", None), "id", "")
            attr = f.attr if isinstance(f, ast.Attribute) else getattr(f, "id", "")
            if attr == "sleep":
                found.add(f"{fn.name}:SLEEPS")
            if (owner in ("requests", "httpx") and attr in NET) or attr == "urlopen":
                found.add(f"{fn.name}:REAL_NETWORK")
            if owner == "random" and attr in RANDOM:
                found.add(f"{fn.name}:UNSEEDED_RANDOM")
    return sorted(found)
