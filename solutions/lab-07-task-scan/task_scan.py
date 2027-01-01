"""Lab 7 reference solution."""

import ast

OBJECT_NAMES = {"instance", "obj", "request", "user", "shipment"}


def _deco_name(d):
    t = d.func if isinstance(d, ast.Call) else d
    if isinstance(t, ast.Attribute):
        return t.attr
    return t.id if isinstance(t, ast.Name) else ""


def _is_atomic(expr):
    t = expr.func if isinstance(expr, ast.Call) else expr
    if isinstance(t, ast.Attribute):
        return t.attr == "atomic"
    return isinstance(t, ast.Name) and t.id == "atomic"


def _direct_calls(node):
    for child in ast.iter_child_nodes(node):
        if isinstance(child, (ast.Lambda, ast.FunctionDef)):
            continue
        if isinstance(child, ast.Call):
            yield child
        yield from _direct_calls(child)


def scan(source):
    found = set()
    for fn in ast.walk(ast.parse(source)):
        if not isinstance(fn, ast.FunctionDef):
            continue
        for d in fn.decorator_list:
            if _deco_name(d) in ("shared_task", "task"):
                if any(a.arg in OBJECT_NAMES for a in fn.args.args):
                    found.add(f"{fn.name}:TASK_TAKES_OBJECT")
                keys = {k.arg for k in d.keywords} if isinstance(d, ast.Call) else set()
                if not keys & {"time_limit", "soft_time_limit"}:
                    found.add(f"{fn.name}:NO_TIME_LIMIT")
        for w in ast.walk(fn):
            if isinstance(w, ast.With) and any(_is_atomic(i.context_expr) for i in w.items):
                for c in _direct_calls(w):
                    if isinstance(c.func, ast.Attribute) and c.func.attr in ("delay", "apply_async"):
                        found.add(f"{fn.name}:DELAY_IN_ATOMIC")
    return sorted(found)
