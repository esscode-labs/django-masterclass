"""Every starter fails with a hint, every reference solution passes, and the runner behaves."""

import pytest
from checks import labs
from checks.run import main

LABS = sorted(labs.CHECKS)


def test_twenty_four_labs():
    assert LABS == [f"lab-{n:02d}" for n in range(1, 25)]


@pytest.mark.parametrize("lab", LABS)
def test_starter_fails_with_a_hint(lab, capsys):
    assert main([lab]) == 1
    out = capsys.readouterr().out
    assert f"FAIL {lab}:" in out and "hint:" in out


@pytest.mark.parametrize("lab", LABS)
def test_solution_passes(lab, capsys):
    assert main([lab, "--solutions"]) == 0
    assert f"PASS {lab}" in capsys.readouterr().out


def test_all_starters_zero_pass_all_solutions_pass(capsys):
    assert main(["all"]) == 1
    assert "0 of 24 passed" in capsys.readouterr().out
    assert main(["all", "--solutions"]) == 0
    assert "24 of 24 passed" in capsys.readouterr().out


def test_capstone_scores_are_three_grades(capsys):
    assert main(["lab-18", "--solutions"]) == 0
    assert (
        "scores: architecture 100, data and async 100, API and operations 100"
        in capsys.readouterr().out
    )
    assert main(["lab-18"]) == 1
    assert "architecture 0" in capsys.readouterr().out


def test_unknown_lab_prints_usage(capsys):
    assert main(["lab-99"]) == 2
    assert "python -m checks" in capsys.readouterr().out


def test_behaviour_score_is_three_grades(capsys):
    assert main(["lab-23", "--solutions"]) == 0
    assert "scores: data 100, background work 100, API 100" in capsys.readouterr().out
    assert main(["lab-23"]) == 1
    assert "scores: data" in capsys.readouterr().out
