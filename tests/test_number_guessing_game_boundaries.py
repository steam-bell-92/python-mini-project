"""Boundary checks for the Number Guessing Game's interactive main().

The game reads choices and guesses through imported helpers and chooses a
secret number randomly, so the tests replace those external inputs with
controlled values and capture the printed output.
"""

import importlib.util
from pathlib import Path
from unittest.mock import patch

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = (
    PROJECT_ROOT
    / "games"
    / "Number-Guessing-Game"
    / "Number-Guessing-Game.py"
)


@pytest.fixture
def game():
    spec = importlib.util.spec_from_file_location("number_guessing_game", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_game(game, difficulty, guesses, secret):
    """Run one round with deterministic choices, guesses, and secret number."""
    with (
        patch.object(game, "get_choice", side_effect=[difficulty, "n"]),
        patch.object(game, "get_int", side_effect=guesses) as get_int,
        patch.object(game.random, "randint", return_value=secret) as randint,
    ):
        game.main()
    randint.assert_called_once_with(game.MIN_NUMBER, game.MAX_NUMBER)
    return get_int


@pytest.mark.parametrize(
    ("difficulty", "attempt_limit"),
    [("1", 15), ("2", 10), ("3", 5)],
)
def test_difficulty_choices_use_the_documented_attempt_limits(
    game, capsys, difficulty, attempt_limit
):
    # Source precondition: DIFFICULTY_ATTEMPTS at Number-Guessing-Game.py:21-25.
    run_game(game, difficulty, [50], 50)

    output = capsys.readouterr().out
    assert f"You have {attempt_limit} attempts." in output
    assert f"Attempts: 1/{attempt_limit}" in output


def test_smallest_supported_guess_is_accepted(game, capsys):
    # Source precondition: MIN_NUMBER is 1 at Number-Guessing-Game.py:17.
    run_game(game, "1", [1], 1)

    output = capsys.readouterr().out
    assert "You have 15 attempts." in output
    assert "Attempts: 1/15" in output
    assert "Guesses: 1" in output


def test_ordinary_guess_is_accepted(game, capsys):
    # Source preconditions: difficulty 2 allows 10 tries (lines 21-25), and
    # guesses from 1 through 100 pass main()'s range check (lines 76-78).
    run_game(game, "2", [50], 50)

    output = capsys.readouterr().out
    assert "You have 10 attempts." in output
    assert "Attempts: 1/10" in output
    assert "Guesses: 50" in output


def test_largest_supported_guess_is_accepted(game, capsys):
    # Source precondition: MAX_NUMBER is 100 at Number-Guessing-Game.py:18.
    run_game(game, "3", [100], 100)

    output = capsys.readouterr().out
    assert "You have 5 attempts." in output
    assert "Attempts: 1/5" in output
    assert "Guesses: 100" in output


def test_guesses_outside_the_range_do_not_use_attempts_or_enter_history(
    game, capsys
):
    # Source preconditions: main() checks the inclusive range at lines 76-78,
    # then increments attempts and appends to guess_history at lines 80-81.
    get_int = run_game(game, "1", [0, 101, 100], 100)

    output = capsys.readouterr().out
    assert output.count("Enter a number between 1 and 100.") == 2
    assert [call.kwargs["prompt"] for call in get_int.call_args_list] == [
        "\n👉 Guess (15 left): ",
        "\n👉 Guess (15 left): ",
        "\n👉 Guess (15 left): ",
    ]
    assert "Attempts: 1/15" in output
    assert "Guesses: 100" in output
    assert "0, 101" not in output
