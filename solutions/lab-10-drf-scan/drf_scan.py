"""Lab 10 reference solution."""

import ast


def _assigns(cls, name):
    for n in cls.body:
        if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in n.targets):
            yield n


def _base(b):
    return b.attr if isinstance(b, ast.Attribute) else getattr(b, "id", "")


def scan(source):
    found = set()
    for cls in ast.walk(ast.parse(source)):
        if not isinstance(cls, ast.ClassDef):
            continue
        for inner in cls.body:
            if isinstance(inner, ast.ClassDef) and inner.name == "Meta":
                if any(isinstance(a.value, ast.Constant) and a.value.value == "__all__" for a in _assigns(inner, "fields")):
                    found.add(f"{cls.name}:SERIALIZER_ALL_FIELDS")
                elif list(_assigns(inner, "exclude")):
                    found.add(f"{cls.name}:SERIALIZER_ALL_FIELDS")
        if any(_base(b).endswith(("ViewSet", "APIView")) for b in cls.bases):
            if not list(_assigns(cls, "permission_classes")):
                found.add(f"{cls.name}:VIEWSET_NO_PERMISSIONS")
            unscoped = any(
                isinstance(a.value, ast.Call)
                and isinstance(a.value.func, ast.Attribute)
                and a.value.func.attr == "all"
                and isinstance(a.value.func.value, ast.Attribute)
                and a.value.func.value.attr == "objects"
                for a in _assigns(cls, "queryset")
            )
            has_get = any(isinstance(n, ast.FunctionDef) and n.name == "get_queryset" for n in cls.body)
            if unscoped and not has_get:
                found.add(f"{cls.name}:VIEWSET_UNSCOPED")
    return sorted(found)
