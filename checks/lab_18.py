"""Lab 18: the capstone score (three grades over labs 16 and 17)."""

from . import capstone
from .lib import Fail, need


def _sibling(d, prefix):
    for p in sorted(d.parent.iterdir()):
        if p.is_dir() and p.name.startswith(prefix):
            return p
    raise Fail(f"no folder {prefix}* next to {d.name}", "restore the lab folders")


def check(d):
    found = capstone.findings(_sibling(d, "lab-16-"), capstone.CP1_FILES) | capstone.findings(
        _sibling(d, "lab-17-"), capstone.CP2_FILES
    )
    sc = capstone.scores(found)
    line = ", ".join(f"{k} {v}" for k, v in sc.items())
    print(f"scores: {line}")
    need(all(v == 100 for v in sc.values()), f"scores: {line}. Open findings: " + capstone.explain(found), "fix labs 16 and 17 first, then run this score again")
