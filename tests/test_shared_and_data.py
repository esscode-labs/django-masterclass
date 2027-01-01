"""Drift guards: shared files stay byte-identical to the sibling playground, and the fixtures stay clean."""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SIB = ROOT.parent / "django-first-app-safely"
SHARED = [
    "harness/__init__.py",
    "harness/hygiene.py",
    "checks/__init__.py",
    "checks/__main__.py",
    "checks/run.py",
    "checks/lib.py",
    "pytest.ini",
    "requirements.txt",
    "templates/evidence.md",
    ".gitignore",
    "tests/conftest.py",
    "tests/solutions_loader.py",
]


@pytest.mark.skipif(
    not SIB.is_dir(),
    reason="the sibling playground is not next to this one (standalone copy)",
)
@pytest.mark.parametrize("rel", SHARED)
def test_shared_file_is_identical_to_the_sibling(rel):
    assert (ROOT / rel).read_bytes() == (SIB / rel).read_bytes(), (
        f"{rel} drifted: copy it again, do not edit it here"
    )


def test_no_real_addresses_or_long_hashes_or_pyc():
    ip = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
    ok = re.compile(r"^(?:192\.0\.2\.\d+|127\.0\.0\.1|0\.0\.0\.0)$")
    longhex = re.compile(r"\b[0-9a-f]{40,}\b")
    for p in ROOT.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts or ".pytest_cache" in p.parts:
            continue
        assert p.suffix != ".pyc", p
        assert p.suffix != ".log", p
        if p.suffix in {".json", ".md", ".py", ".txt", ".yml", ".yaml", ""}:
            t = p.read_text(encoding="utf-8", errors="replace")
            for m in ip.finditer(t):
                assert ok.match(m.group(0)), (p, m.group(0))
            # lab 12 holds HMAC values (64 hex characters) of a fake secret; nothing else may carry a long hex string
            for m in longhex.finditer(t):
                assert p.name == "scenarios.json" and "lab-12" in p.parts, (
                    p,
                    m.group(0)[:12],
                )


def test_every_lab_has_both_readmes_and_a_solution_folder():
    labs = sorted(p.name for p in (ROOT / "labs").iterdir() if p.is_dir())
    sols = sorted(p.name for p in (ROOT / "solutions").iterdir() if p.is_dir())
    assert labs == sols and len(labs) == 18
    for name in labs:
        assert (ROOT / "labs" / name / "README.md").is_file(), name
        assert (ROOT / "labs" / name / "README.es.md").is_file(), name


def test_fixtures_are_valid_json_and_have_expected_answers():
    for d in sorted((ROOT / "data/fixtures/dj").iterdir()):
        sc = json.loads((d / "scenarios.json").read_text(encoding="utf-8"))
        exp = json.loads((d / "expected.json").read_text(encoding="utf-8"))
        assert isinstance(sc, dict) and isinstance(exp, dict), d.name
        if "scenarios" in sc and isinstance(sc["scenarios"], list):
            assert all(s["id"] in exp for s in sc["scenarios"]), d.name
