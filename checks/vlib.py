"""Helpers specific to this playground (the shared `lib.py` stays byte-identical to the sibling playgrounds)."""

from .lib import Fail, data_json, load_module, need

FIX = "fixtures/dj"


def fx(rel):
    return data_json(f"{FIX}/{rel}")


def student_fn(d, filename, name):
    mod = load_module(d, filename)
    need(
        callable(getattr(mod, name, None)),
        f"{filename} has no function {name}()",
        f"keep the starter's `def {name}(...)` and fill it in",
    )
    return getattr(mod, name)


def call(fn, *args, **kwargs):
    """Call a student function; an exception becomes a Fail with a hint instead of a traceback."""
    try:
        return fn(*args, **kwargs)
    except Fail:
        raise
    except Exception as e:
        raise Fail(
            f"{fn.__name__}() raised {type(e).__name__}: {e}",
            "run the function by hand on one scenario from the fixture and read the error",
        )


def compare_codes(sid, got, exp):
    need(
        isinstance(got, list) and all(isinstance(x, str) for x in got),
        f"scenario {sid}: the function must return a list of strings, got {type(got).__name__}",
        "return a sorted list such as ['DEBUG_ON']; an empty list means no findings",
    )
    if sorted(got) != sorted(exp):
        missing = sorted(set(exp) - set(got))
        extra = sorted(set(got) - set(exp))
        parts = []
        if missing:
            parts.append(f"missed {missing}")
        if extra:
            parts.append(f"reported by mistake {extra}")
        if not parts:
            parts.append("duplicates in the list")
        raise Fail(
            f"scenario {sid}: " + "; ".join(parts),
            "re-read the rule list in the starter and look at that scenario's input once more",
        )
    need(list(got) == sorted(got), f"scenario {sid}: the list is not sorted", "return sorted(...)")
