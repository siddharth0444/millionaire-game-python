from questions import PRIZES, QUESTIONS


def test_every_question_has_a_prize():
    assert len(QUESTIONS) == len(PRIZES)


def test_every_question_has_four_options_including_the_answer():
    for question in QUESTIONS:
        assert len(set(question["options"])) == 4
        assert question["answer"] in question["options"]


def test_prizes_go_up():
    assert PRIZES == sorted(set(PRIZES))
