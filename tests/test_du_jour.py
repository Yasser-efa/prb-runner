"""du_jour on the real bank: which exercise comes after which."""

import shutil
from datetime import datetime, timedelta
from pathlib import Path

import pytest

from prb import cli
from prb.paths import Paths

ROOT = Path(__file__).parent.parent
MORNING = datetime(2026, 12, 2, 8, 0)


@pytest.fixture
def run(tmp_path, capsys, monkeypatch):
    """Run a command on a copy of the bank, starting from an empty progress."""
    monkeypatch.setenv("COLUMNS", "160")
    for name in ("exercices", "_prive"):
        shutil.copytree(ROOT / name, tmp_path / name)

    def execute(command, days=0, minutes=0):
        moment = MORNING + timedelta(days=days, minutes=minutes)
        execute.code = cli.main(command.split(), execute.paths, moment)
        return capsys.readouterr().out

    execute.paths = Paths(tmp_path)
    return execute


def solve(run, exercise_id):
    """Put the reference solution in the student's folder."""
    source = run.paths.private / exercise_id / "solution"
    shutil.copytree(source, run.paths.solutions / exercise_id, dirs_exist_ok=True)


def botch(run, exercise_id):
    """Put a file that cannot pass in the student's folder."""
    (run.paths.solutions / exercise_id / "brouillon.py").write_text("x = 1\n", encoding="utf-8")


def heading(output):
    """Give the first line that is not empty."""
    return next(line for line in output.splitlines() if line.strip())


def test_empty_progress_starts_with_alice_and_bob(run):
    assert "Nouvel exercice : alice_bob " in heading(run("du_jour"))


def test_a_passed_exercise_leads_to_the_next_one(run):
    run("du_jour")
    solve(run, "alice_bob")
    assert "RÉUSSI" in run("verifier", minutes=20)
    output = run("du_jour", minutes=21)
    assert "Nouvel exercice : alice_bob_listes " in heading(output)
    assert "Déjà réussi" not in output


def test_an_exercise_that_is_not_passed_is_resumed(run):
    run("du_jour")
    botch(run, "alice_bob")
    run("verifier", minutes=20)
    assert run.code == 1
    for days, minutes in ((0, 30), (1, 0)):
        output = run("du_jour", days=days, minutes=minutes)
        assert "Reprise : alice_bob, pas encore réussi" in heading(output)
        assert "Nouvel exercice" not in output


def test_an_exercise_left_with_suivant_does_not_block(run):
    run("du_jour")
    botch(run, "alice_bob")
    run("verifier", minutes=20)
    output = run("du_jour --suivant", minutes=25)
    assert "Nouvel exercice : alice_bob_listes " in heading(output)
    assert "Aussi en cours : alice_bob " in output
    solve(run, "alice_bob_listes")
    assert "RÉUSSI" in run("verifier", minutes=50)
    assert "RÉUSSI" in run("verifier", minutes=51), "verifier changed exercise"
    output = run("du_jour", minutes=55)
    assert "Nouvel exercice : decompresser " in heading(output)
    assert "Aussi en cours : alice_bob " in output
    output = run("du_jour", days=1)
    assert "Reprise : decompresser, pas encore réussi" in heading(output)
    assert "en cours : alice_bob, decompresser" in run("progression", days=1, minutes=1)
