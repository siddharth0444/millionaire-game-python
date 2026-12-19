import pytest

import main
from questions import PRIZES, QUESTIONS


def test_every_question_has_a_prize():
    assert len(QUESTIONS) == len(PRIZES)


def test_every_question_has_four_options_including_the_answer():
    for question in QUESTIONS:
        assert len(set(question["options"])) == 4
        assert question["answer"] in question["options"]


def test_prizes_go_up():
    assert PRIZES == sorted(set(PRIZES))


@pytest.fixture
def type_in(monkeypatch):
    """Type the given answers into the game, one per prompt."""

    def start(*answers):
        remaining = iter(answers)
        monkeypatch.setattr("builtins.input", lambda prompt="": next(remaining))

    return start


def test_read_choice_asks_until_it_gets_an_option(type_in):
    type_in("", "hello", "0", "5", "2")
    assert main.read_choice() == 1


@pytest.mark.parametrize("typed, position", [("a", 0), ("D", 3), (" c ", 2), ("1", 0)])
def test_read_choice_accepts_letters_and_numbers(type_in, typed, position):
    type_in(typed)
    assert main.read_choice() == position


@pytest.mark.parametrize(
    "amount, expected",
    [(0, "₹0"), (500, "₹500"), (45000, "₹45,000"), (100000, "₹1,00,000"), (60000000, "₹6,00,00,000")],
)
def test_format_money(amount, expected):
    assert main.format_money(amount) == expected
