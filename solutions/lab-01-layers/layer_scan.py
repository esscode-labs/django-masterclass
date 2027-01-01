"""Lab 1 reference solution."""

import ast


def _names(tree):
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            out.add((node.module or "").split(".")[-1])
            out.update(a.name.split(".")[-1] for a in node.names)
        elif isinstance(node, ast.Import):
            out.update(a.name.split(".")[-1] for a in node.names)
    return out


def scan(files):
    found = set()
    for path, source in files.items():
        name = path.rsplit("/", 1)[-1]
        tree = ast.parse(source)
        names = _names(tree)
        if name == "views.py" and any(isinstance(n, ast.Attribute) and n.attr == "objects" for n in ast.walk(tree)):
            found.add(f"{path}:VIEW_USES_ORM")
        if name == "services.py" and "views" in names:
            found.add(f"{path}:SERVICE_IMPORTS_VIEWS")
        if name == "models.py" and names & {"services", "selectors"}:
            found.add(f"{path}:MODEL_IMPORTS_SERVICES")
    return sorted(found)
