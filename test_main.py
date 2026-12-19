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
