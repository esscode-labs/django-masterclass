"""Lab 16: capstone checkpoint 1 (architecture and data)."""

from . import capstone
from .lib import need


def check(d):
    found = capstone.findings(d, capstone.CP1_FILES) & capstone.CP1_RULES
    need(not found, f"{len(found)} finding(s) still open: " + capstone.explain(found), "fix the files in this folder one finding at a time")
