"""Rules and scores for the capstone (labs 16 to 18) over the synthetic project Rookhill Dispatch.

The rules read the text of the student's files with `ast`; nothing is imported or run. Every rule is a course rule.
"""

import ast

from .lib import Fail, text

WRITES = {"create", "save", "update", "delete", "bulk_create", "bulk_update"}
LOG_METHODS = {"debug", "info", "warning", "error", "exception", "critical"}
SECRETISH = ("token", "password", "secret", "key")

CP1_FILES = ["models.py", "selectors.py", "services.py", "views.py"]
CP2_FILES = ["tasks.py", "api.py", "webhooks.py", "logs.py"]

# function or class each file must still define, so that deleting the code cannot pass
REQUIRED = {
    "selectors.py": ["list_shipments"],
    "services.py": ["assign_courier", "search"],
    "views.py": ["shipment_list"],
    "tasks.py": ["send_label", "create_shipment"],
    "api.py": ["ShipmentSerializer", "ShipmentViewSet"],
    "webhooks.py": ["receive"],
    "logs.py": ["log_login"],
}

CATEGORIES = {
    "architecture": ["VIEW_USES_ORM", "SERVICE_TAKES_REQUEST", "SELECTOR_WRITES"],
    "data and async": [
        "LOOP_QUERY",
        "SERVICE_NO_ATOMIC",
        "SQL_GLUED",
        "NO_TIME_LIMIT",
        "DELAY_IN_ATOMIC",
        "TASK_TAKES_OBJECT",
    ],
    "API and operations": [
        "SERIALIZER_ALL_FIELDS",
        "VIEWSET_NO_PERMISSIONS",
        "VIEWSET_UNSCOPED",
        "WEBHOOK_NO_SIGNATURE",
        "WEBHOOK_NO_ONCE",
        "LOG_SECRET",
    ],
}
CP1_RULES = {
    "VIEW_USES_ORM",
    "SERVICE_TAKES_REQUEST",
    "SELECTOR_WRITES",
    "LOOP_QUERY",
    "SERVICE_NO_ATOMIC",
    "SQL_GLUED",
}
CP2_RULES = set(sum(CATEGORIES.values(), [])) - CP1_RULES

HINTS = {
    "VIEW_USES_ORM": "views.py must not touch `.objects`: ask a function in selectors.py",
    "SERVICE_TAKES_REQUEST": "a service takes plain values (user, ids), never `request`",
    "SELECTOR_WRITES": "selectors only read: move the write into a service",
    "LOOP_QUERY": "a query inside a loop is an N+1: fetch once before the loop with select_related or prefetch_related",
    "SERVICE_NO_ATOMIC": "two or more writes in one service need `with transaction.atomic():`",
    "SQL_GLUED": "pass values as parameters (params=[...]), never glue them into the SQL string",
    "NO_TIME_LIMIT": "give the task decorator soft_time_limit and time_limit",
    "DELAY_IN_ATOMIC": "queue the task with transaction.on_commit(lambda: task.delay(...)) so it runs after the commit",
    "TASK_TAKES_OBJECT": "a task takes an id, not a model object",
    "SERIALIZER_ALL_FIELDS": "list the fields one by one; never fields = '__all__' or exclude",
    "VIEWSET_NO_PERMISSIONS": "set permission_classes on the viewset",
    "VIEWSET_UNSCOPED": "replace queryset = X.objects.all() with get_queryset filtered by the owner",
    "WEBHOOK_NO_SIGNATURE": "call verify_signature(...) first and refuse the request when it is false",
    "WEBHOOK_NO_ONCE": "route the payload through handle_once(...) so a repeated event is handled once",
    "LOG_SECRET": "never put a token, password or key in a log line; log ids with %s arguments",
}


def _tree(d, name):
    src = text(d, name)
    try:
        return ast.parse(src)
    except SyntaxError as e:
        raise Fail(
            f"{name} has a syntax error on line {e.lineno}",
            "fix the syntax, the scorer reads the file with ast",
        )


def _functions(tree):
    return [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]


def _is_atomic(expr):
    t = expr.func if isinstance(expr, ast.Call) else expr
    if isinstance(t, ast.Attribute):
        return t.attr == "atomic"
    return isinstance(t, ast.Name) and t.id == "atomic"


def _writes(fn):
    return sum(
        1
        for n in ast.walk(fn)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Attribute)
        and n.func.attr in WRITES
    )


def _atomic(fn):
    if any(_is_atomic(d) for d in fn.decorator_list):
        return True
    return any(
        isinstance(n, ast.With) and any(_is_atomic(i.context_expr) for i in n.items)
        for n in ast.walk(fn)
    )


def _direct_calls(node):
    """Calls below node that are not inside a lambda or an inner function (the on_commit pattern is fine)."""
    for child in ast.iter_child_nodes(node):
        if isinstance(child, (ast.Lambda, ast.FunctionDef)):
            continue
        if isinstance(child, ast.Call):
            yield child
        yield from _direct_calls(child)


def _called_names(fn):
    out = set()
    for n in ast.walk(fn):
        if isinstance(n, ast.Call):
            out.add(
                n.func.attr
                if isinstance(n.func, ast.Attribute)
                else getattr(n.func, "id", "")
            )
    return out


def _deco_name(d):
    t = d.func if isinstance(d, ast.Call) else d
    return t.attr if isinstance(t, ast.Attribute) else getattr(t, "id", "")


def _loop_query(tree):
    for loop in ast.walk(tree):
        if isinstance(loop, (ast.For, ast.While)):
            for stmt in loop.body:
                if any(
                    isinstance(n, ast.Attribute) and n.attr == "objects"
                    for n in ast.walk(stmt)
                ):
                    return True
    return False


def _glued(tree):
    for n in ast.walk(tree):
        if (
            isinstance(n, ast.Call)
            and isinstance(n.func, ast.Attribute)
            and n.func.attr in ("raw", "execute")
            and n.args
        ):
            a = n.args[0]
            if isinstance(a, (ast.JoinedStr, ast.BinOp)):
                return True
            if (
                isinstance(a, ast.Call)
                and isinstance(a.func, ast.Attribute)
                and a.func.attr == "format"
            ):
                return True
    return False


def _require(d, name, tree):
    have = {
        n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.ClassDef))
    }
    for want in REQUIRED.get(name, []):
        if want not in have:
            raise Fail(
                f"{name} no longer defines {want}",
                f"keep {want} in {name} and fix it instead of deleting it",
            )


def findings(d, files):
    """Return a set of rule codes that fire in the given project files of folder d."""
    found = set()
    for name in files:
        tree = _tree(d, name)
        _require(d, name, tree)
        fns = _functions(tree)
        if name == "views.py" and any(
            isinstance(n, ast.Attribute) and n.attr == "objects" for n in ast.walk(tree)
        ):
            found.add("VIEW_USES_ORM")
        if name == "services.py":
            for fn in fns:
                if any(a.arg == "request" for a in fn.args.args):
                    found.add("SERVICE_TAKES_REQUEST")
                if _writes(fn) >= 2 and not _atomic(fn):
                    found.add("SERVICE_NO_ATOMIC")
        if name == "selectors.py" and any(_writes(fn) for fn in fns):
            found.add("SELECTOR_WRITES")
        if _loop_query(tree):
            found.add("LOOP_QUERY")
        if _glued(tree):
            found.add("SQL_GLUED")
        if name == "tasks.py":
            for fn in fns:
                for dec in fn.decorator_list:
                    if _deco_name(dec) in ("shared_task", "task"):
                        if any(
                            a.arg in {"instance", "obj", "request", "user", "shipment"}
                            for a in fn.args.args
                        ):
                            found.add("TASK_TAKES_OBJECT")
                        keys = (
                            {k.arg for k in dec.keywords}
                            if isinstance(dec, ast.Call)
                            else set()
                        )
                        if not keys & {"time_limit", "soft_time_limit"}:
                            found.add("NO_TIME_LIMIT")
                for w in ast.walk(fn):
                    if isinstance(w, ast.With) and any(
                        _is_atomic(i.context_expr) for i in w.items
                    ):
                        for c in _direct_calls(w):
                            if isinstance(c.func, ast.Attribute) and c.func.attr in ("delay", "apply_async"):
                                found.add("DELAY_IN_ATOMIC")
        if name == "api.py":
            for cls in [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]:
                for inner in cls.body:
                    if isinstance(inner, ast.ClassDef) and inner.name == "Meta":
                        for a in inner.body:
                            if isinstance(a, ast.Assign):
                                tgt = [
                                    t.id for t in a.targets if isinstance(t, ast.Name)
                                ]
                                if "exclude" in tgt or (
                                    "fields" in tgt
                                    and isinstance(a.value, ast.Constant)
                                    and a.value.value == "__all__"
                                ):
                                    found.add("SERIALIZER_ALL_FIELDS")
                bases = [
                    b.attr if isinstance(b, ast.Attribute) else getattr(b, "id", "")
                    for b in cls.bases
                ]
                if any(b.endswith(("ViewSet", "APIView")) for b in bases):
                    names = {
                        t.id
                        for a in cls.body
                        if isinstance(a, ast.Assign)
                        for t in a.targets
                        if isinstance(t, ast.Name)
                    }
                    if "permission_classes" not in names:
                        found.add("VIEWSET_NO_PERMISSIONS")
                    has_get = any(
                        isinstance(n, ast.FunctionDef) and n.name == "get_queryset"
                        for n in cls.body
                    )
                    for a in cls.body:
                        if (
                            isinstance(a, ast.Assign)
                            and any(
                                isinstance(t, ast.Name) and t.id == "queryset"
                                for t in a.targets
                            )
                            and isinstance(a.value, ast.Call)
                            and isinstance(a.value.func, ast.Attribute)
                            and a.value.func.attr == "all"
                            and not has_get
                        ):
                            found.add("VIEWSET_UNSCOPED")
        if name == "webhooks.py":
            for fn in fns:
                if fn.name == "receive":
                    called = _called_names(fn)
                    if "verify_signature" not in called:
                        found.add("WEBHOOK_NO_SIGNATURE")
                    if "handle_once" not in called:
                        found.add("WEBHOOK_NO_ONCE")
        if name == "logs.py":
            for n in ast.walk(tree):
                if (
                    isinstance(n, ast.Call)
                    and isinstance(n.func, ast.Attribute)
                    and n.func.attr in LOG_METHODS
                    and n.args
                ):
                    a = n.args[0]
                    if isinstance(a, ast.JoinedStr):
                        for v in a.values:
                            if isinstance(v, ast.FormattedValue):
                                for inner in ast.walk(v.value):
                                    if isinstance(inner, ast.Name) and any(
                                        s in inner.id.lower() for s in SECRETISH
                                    ):
                                        found.add("LOG_SECRET")
    return found


def explain(found):
    return "; ".join(f"{c}: {HINTS[c]}" for c in sorted(found))


def scores(found):
    out = {}
    for cat, rules in CATEGORIES.items():
        out[cat] = round(100 * sum(1 for r in rules if r not in found) / len(rules))
    return out
