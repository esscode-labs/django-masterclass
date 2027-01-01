"""Lab 2 starter: audit a selectors.py and a services.py.

`files` maps a path to source text. Only the file name counts. Return a sorted list of strings (empty when fine).
A "write call" is a call of a method named create, save, update, delete, bulk_create or bulk_update.
  "<path>:<function>:SELECTOR_WRITES"     a function in selectors.py contains a write call
  "<path>:<function>:SERVICE_TAKES_REQUEST" a function in services.py has a parameter named request
  "<path>:<function>:SERVICE_NO_ATOMIC"   a function in services.py has two or more write calls and is not atomic
A function is atomic when it has a decorator `atomic` (Name, Attribute or Call of either) or contains a `with`
whose item is a call to `atomic` (`transaction.atomic()` or `atomic()`).
"""

import ast

WRITES = {"create", "save", "update", "delete", "bulk_create", "bulk_update"}


def audit(files):
    found = set()
    # TODO: for each file, ast.parse it and look at every function (ast.FunctionDef) with the rules above
    return sorted(found)
