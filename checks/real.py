"""Runner for the real-Django labs (19 to 23): runs pytest-django tests from real/tests against the lab folder.

The tests run in a child process (clean Django state, your file loaded from LAB_DIR). Django, DRF, Celery and
pytest-django must be installed: `pip install -r requirements.txt`."""

import importlib.util
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

from .lib import ROOT, Fail

REAL = ROOT / "real"
NEEDED = ("django", "rest_framework", "celery", "pytest_django")


def ensure_installed():
    missing = [m for m in NEEDED if importlib.util.find_spec(m) is None]
    if missing:
        raise Fail(
            f"the real labs need these packages, which are not installed: {', '.join(missing)}",
            "run: pip install -r requirements.txt (inside your virtual environment), then run the check again",
        )


def run_tests(test_file, lab_dir):
    """Return a list of (test name, passed, message) for one real test file against one lab folder."""
    ensure_installed()
    with tempfile.TemporaryDirectory() as tmp:
        xml_path = Path(tmp) / "result.xml"
        env = dict(os.environ, LAB_DIR=str(lab_dir), PYTHONDONTWRITEBYTECODE="1")
        proc = subprocess.run(
            [
                sys.executable,
                "-m",
                "pytest",
                "-c",
                str(REAL / "pytest.ini"),
                "--rootdir",
                str(REAL),
                str(REAL / "tests" / test_file),
                f"--junitxml={xml_path}",
                "--tb=line",
            ],
            capture_output=True,
            text=True,
            env=env,
            timeout=180,
        )
        if not xml_path.is_file():
            tail = (proc.stdout + proc.stderr).strip().splitlines()[-6:]
            raise Fail(
                "the real tests could not start: " + " | ".join(tail)[:400],
                "read the error above; fix the import in your file",
            )
        out = []
        for case in ET.parse(xml_path).getroot().iter("testcase"):
            bad = case.find("failure")
            if bad is None:
                bad = case.find("error")
            msg = (
                ""
                if bad is None
                else (bad.get("message") or (bad.text or ""))
                .strip()
                .splitlines()[0][:300]
            )
            out.append((case.get("name"), bad is None, msg))
        if not out:
            tail = (proc.stdout + proc.stderr).strip().splitlines()[-6:]
            raise Fail(
                "no real test ran: " + " | ".join(tail)[:400],
                "check that your lab file imports without errors",
            )
        return out


def check_lab(d, test_file, hints):
    """Fail on the first failing real test, with the message and the hint written for that test."""
    for name, ok, msg in run_tests(test_file, d):
        if not ok:
            raise Fail(
                f"{name}: {msg}",
                hints.get(
                    name,
                    "read the lab README and the docstring at the top of your file",
                ),
            )


def sibling(d, prefix):
    for p in sorted(Path(d).parent.iterdir()):
        if p.is_dir() and p.name.startswith(prefix):
            return p
    raise Fail(f"no folder {prefix}* next to {Path(d).name}", "restore the lab folders")
