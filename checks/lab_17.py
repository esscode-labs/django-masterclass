"""Lab 17: capstone checkpoint 2 (async, API and operations)."""

from . import capstone
from .lib import need


def check(d):
    found = capstone.findings(d, capstone.CP2_FILES) & capstone.CP2_RULES
    need(not found, f"{len(found)} finding(s) still open: " + capstone.explain(found), "fix the files in this folder one finding at a time")
