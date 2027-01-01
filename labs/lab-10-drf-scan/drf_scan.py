"""Lab 10 starter: scan a DRF api.py (source text).

Return a sorted list of "Class:CODE" strings (empty when fine).
  SERIALIZER_ALL_FIELDS    an inner class Meta assigns fields = "__all__" (or assigns exclude at all)
  VIEWSET_NO_PERMISSIONS   a class with a base name ending in ViewSet or APIView has no assignment to permission_classes
  VIEWSET_UNSCOPED         such a class assigns queryset = <something>.objects.all() and defines no method get_queryset
The code names the OUTER class (for Meta, the serializer that contains it).
"""

import ast


def scan(source):
    found = set()
    # TODO: visit every ast.ClassDef and apply the three rules
    return sorted(found)
