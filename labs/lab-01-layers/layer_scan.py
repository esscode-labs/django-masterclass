"""Lab 1 starter: find layer breaks in the Rookhill Dispatch project.

`files` maps a path (for example "dispatch/views.py") to the text of that file. Return a sorted list of
"path:CODE" strings (empty when fine). The layers are: views -> services -> selectors and models.
  VIEW_USES_ORM           a file named views.py uses the attribute `.objects` anywhere (a view must ask a selector or a service)
  SERVICE_IMPORTS_VIEWS   a file named services.py imports something named views (module or imported name)
  MODEL_IMPORTS_SERVICES  a file named models.py imports something named services or selectors (module or imported name)
Only the file name counts (the part after the last slash).
"""

import ast


def scan(files):
    found = set()
    # TODO: parse each source with ast.parse and apply the three rules above
    return sorted(found)
