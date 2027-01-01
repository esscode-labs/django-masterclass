"""Lab 2 reference solution."""

import ast

WRITES = {"create", "save", "update", "delete", "bulk_create", "bulk_update"}


def _is_atomic(node):
    target = node.func if isinstance(node, ast.Call) else node
    if isinstance(target, ast.Attribute):
        return target.attr == "atomic"
    return isinstance(target, ast.Name) and target.id == "atomic"


def _atomic(fn):
    if any(_is_atomic(d) for d in fn.decorator_list):
        return True
    for node in ast.walk(fn):
        if isinstance(node, ast.With) and any(_is_atomic(i.context_expr) for i in node.items):
            return True
    return False


def _writes(fn):
    return sum(
        1
        for n in ast.walk(fn)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in WRITES
    )


def audit(files):
    found = set()
    for path, source in files.items():
        name = path.rsplit("/", 1)[-1]
        if name not in ("selectors.py", "services.py"):
            continue
        for fn in ast.walk(ast.parse(source)):
            if not isinstance(fn, ast.FunctionDef):
                continue
            if name == "selectors.py" and _writes(fn):
                found.add(f"{path}:{fn.name}:SELECTOR_WRITES")
            if name == "services.py":
                if any(a.arg == "request" for a in fn.args.args):
                    found.add(f"{path}:{fn.name}:SERVICE_TAKES_REQUEST")
                if _writes(fn) >= 2 and not _atomic(fn):
                    found.add(f"{path}:{fn.name}:SERVICE_NO_ATOMIC")
    return sorted(found)
