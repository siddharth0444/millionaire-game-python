import subprocess
import sys

import pytest

import main
from questions import PRIZES, QUESTIONS, SAFE_PRIZES

# The first question of every level, so the tests know what will be asked
GAME = [next(q for q in QUESTIONS if q["level"] == level) for level in range(1, len(PRIZES) + 1)]


def test_every_prize_has_a_question_and_every_question_a_prize():
    assert {question["level"] for question in QUESTIONS} == set(range(1, len(PRIZES) + 1))


def test_every_level_has_four_questions():
    levels = [question["level"] for question in QUESTIONS]
    assert {levels.count(level) for level in levels} == {4}


def test_questions_are_listed_by_level():
    levels = [question["level"] for question in QUESTIONS]
    assert levels == sorted(levels)


def test_every_question_has_four_options_including_the_answer():
    for question in QUESTIONS:
        assert len(set(question["options"])) == 4
        assert question["answer"] in question["options"]


def test_prizes_go_up():
    assert sorted(set(PRIZES)) == PRIZES


@pytest.fixture(autouse=True)
def best_file(monkeypatch, tmp_path):
    """Keep the tests away from the player's own best prize."""
    monkeypatch.setattr(main, "BEST_FILE", tmp_path / "best.txt")
    return main.BEST_FILE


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


def correct_letters():
    """The right answer to every question, as the letter a player would type."""
    return ["abcd"[q["options"].index(q["answer"])] for q in GAME]


def test_answering_everything_wins_the_top_prize(type_in):
    type_in(*correct_letters())
    assert main.play(GAME) == PRIZES[-1]


def test_a_wrong_first_answer_wins_nothing(type_in):
    type_in("a")
    assert main.play(GAME) == 0


def test_safe_prizes_are_on_the_ladder():
    assert set(SAFE_PRIZES) <= set(PRIZES)


def wrong_letter(question):
    """The first wrong option of a question."""
    return next(x for x, option in zip("abcd", question["options"]) if option != question["answer"])


@pytest.mark.parametrize("number_right, expected", [(3, 0), (4, 450_000), (7, 450_000), (8, 3_000_000)])
def test_a_wrong_answer_drops_to_the_last_safe_prize(type_in, number_right, expected):
    type_in(*correct_letters()[:number_right], wrong_letter(GAME[number_right]))
    assert main.play(GAME) == expected


def test_quitting_keeps_the_money_won_so_far(type_in):
    type_in(*correct_letters()[:2], "q")
    assert main.play(GAME) == PRIZES[1]


def test_fifty_fifty_leaves_the_answer_and_one_wrong_option():
    for question in QUESTIONS:
        left = main.fifty_fifty(question)
        assert len(left) == 2
        assert question["answer"] in left
        assert left <= set(question["options"])


def test_fifty_fifty_works_only_once(type_in, capsys):
    type_in("50", "50", "q")
    main.play(GAME)
    assert capsys.readouterr().out.count("already used") == 1


def test_options_removed_by_the_fifty_fifty_cannot_be_picked(type_in, capsys):
    # All four letters are typed; the two removed ones are refused and the game goes on
    type_in("50", "a", "b", "c", "d", "q")
    main.random.seed(0)
    main.play(GAME)
    assert "removed that option" in capsys.readouterr().out


def test_main_says_how_much_the_player_leaves_with(type_in, capsys):
    type_in("q", "q")
    main.main()
    assert "You leave with ₹0" in capsys.readouterr().out


def test_play_asks_only_the_questions_it_is_given(type_in, capsys):
    type_in(*correct_letters()[:2])
    assert main.play(GAME[:2]) == PRIZES[1]
    assert "Question 2 of 2" in capsys.readouterr().out


def test_shuffling_keeps_the_same_options_and_leaves_the_original_alone():
    question = QUESTIONS[0]
    before = list(question["options"])
    orders = {tuple(main.shuffle_options(question)["options"]) for _ in range(200)}
    assert len(orders) > 1
    assert all(sorted(order) == sorted(before) for order in orders)
    assert question["options"] == before


def test_main_plays_again_until_the_player_quits(type_in, capsys):
    type_in("q", "", "q", "q")
    main.main()
    assert capsys.readouterr().out.count("You leave with") == 2


def test_the_best_prize_is_kept_between_games(monkeypatch, type_in, capsys):
    prizes = iter([450_000, 0])
    monkeypatch.setattr(main, "play", lambda questions: next(prizes))
    type_in("", "q")
    main.main()
    assert capsys.readouterr().out.count("Your best so far is ₹4,50,000") == 1


def test_the_safe_amount_is_shown_once_there_is_one(type_in, capsys):
    type_in(*correct_letters()[:5], "q")
    main.play(GAME)
    # Won with question 4, so shown for questions 5 and 6
    assert capsys.readouterr().out.count("₹4,50,000 is safe") == 2


def test_the_audience_votes_only_for_the_options_left():
    question = QUESTIONS[0]
    left = main.fifty_fifty(question)
    votes = main.audience_poll(question, left)
    assert set(votes) == left
    assert sum(votes.values()) == 100


def test_the_audience_usually_favours_the_answer():
    main.random.seed(0)
    question = QUESTIONS[0]
    polls = [main.audience_poll(question, question["options"]) for _ in range(100)]
    assert sum(max(votes, key=votes.get) == question["answer"] for votes in polls) > 90


def test_the_audience_poll_works_only_once(type_in, capsys):
    type_in("poll", "poll", "50", "q")
    main.play(GAME)
    out = capsys.readouterr().out
    assert out.count("already used your audience poll") == 1
    assert "already used your 50:50" not in out


def test_the_prize_ladder_marks_the_current_and_safe_prizes(type_in, capsys):
    type_in("prizes", "q")
    main.play(GAME)
    lines = capsys.readouterr().out.splitlines()
    assert "> ₹1,00,000" in lines
    assert "  ₹4,50,000  (safe)" in lines
    assert sum(line.startswith(">") for line in lines) == 1


def test_every_question_has_a_fact():
    assert all(question["fact"].endswith(".") for question in QUESTIONS)


def test_the_fact_is_shown_after_right_and_wrong_answers(type_in, capsys):
    type_in(correct_letters()[0], wrong_letter(GAME[1]))
    main.play(GAME)
    out = capsys.readouterr().out
    assert GAME[0]["fact"] in out
    assert GAME[1]["fact"] in out


def test_a_game_has_one_question_from_each_level():
    assert [question["level"] for question in main.pick_questions()] == list(range(1, len(PRIZES) + 1))


def test_no_question_is_listed_twice():
    assert len({question["question"] for question in QUESTIONS}) == len(QUESTIONS)


def test_questions_already_asked_are_avoided_while_there_are_others():
    asked = set()
    for _ in range(4):  # every level has four questions
        names = {question["question"] for question in main.pick_questions(asked)}
        assert not names & asked
        asked |= names
    assert len(main.pick_questions(asked)) == len(PRIZES)


def test_the_lifelines_left_are_shown_with_each_question(type_in, capsys):
    type_in("50", *correct_letters()[:1], "q")
    main.play(GAME)
    out = capsys.readouterr().out
    assert out.count("Lifelines left: 50:50, audience poll, phone a friend, switch the question\n") == 1
    assert out.count("Lifelines left: audience poll, phone a friend, switch the question\n") == 1


def test_a_sure_friend_is_right_and_an_unsure_one_picks_an_option_still_left():
    question = GAME[0]
    left = main.fifty_fifty(question)
    calls = [main.phone_a_friend(question, left) for _ in range(200)]
    assert {sure for _, sure in calls} == {True, False}
    assert all(suggestion == question["answer"] for suggestion, sure in calls if sure)
    assert {suggestion for suggestion, sure in calls if not sure} == left


def test_a_friend_can_be_phoned_only_once(type_in, capsys):
    type_in("phone", "phone", "q")
    main.play(GAME)
    out = capsys.readouterr().out
    assert out.count("Your friend says") == 1
    assert out.count("already used your phone a friend") == 1


def test_switching_asks_another_question_from_the_same_level(type_in, monkeypatch):
    monkeypatch.setattr(main, "shuffle_options", lambda question: question)
    type_in("switch", "a")
    question, choice = main.ask(GAME[0], PRIZES[0], {"switch"})
    assert question["level"] == GAME[0]["level"]
    assert question["question"] != GAME[0]["question"]
    assert choice == 0


def test_the_answer_to_a_switched_question_counts(type_in, monkeypatch):
    other = [question for question in QUESTIONS if question["level"] == 1][1]
    monkeypatch.setattr(main, "pick_question", lambda level, asked: other)
    monkeypatch.setattr(main, "shuffle_options", lambda question: question)
    type_in("switch", "abcd"[other["options"].index(other["answer"])], "q")
    assert main.play(GAME) == PRIZES[0]


def test_help_explains_every_lifeline(type_in, capsys):
    type_in("help", "a")
    assert main.read_choice() == 0
    lines = capsys.readouterr().out.splitlines()
    assert set(main.LIFELINES) <= {line.split()[0] for line in lines}
    assert "That is not one of the options." not in lines


def test_the_best_prize_is_remembered_the_next_time(monkeypatch, type_in, best_file, capsys):
    best_file.write_text("450000")
    monkeypatch.setattr(main, "play", lambda questions: 0)
    type_in("q")
    main.main()
    assert "Your best so far is ₹4,50,000" in capsys.readouterr().out
    assert best_file.read_text() == "450000"


def test_a_better_prize_replaces_the_best(monkeypatch, type_in, best_file):
    best_file.write_text("450000")
    monkeypatch.setattr(main, "play", lambda questions: 500_000)
    type_in("q")
    main.main()
    assert best_file.read_text() == "500000"


@pytest.mark.parametrize("text", ["", "lots", "4.5"])
def test_a_damaged_best_file_is_ignored(best_file, text):
    best_file.write_text(text)
    assert main.load_best() is None


def test_a_returning_player_sees_their_best_prize_first(type_in, best_file, capsys):
    best_file.write_text("450000")
    type_in("q", "q")
    main.main()
    assert capsys.readouterr().out.startswith("Welcome back! Your best prize is ₹4,50,000")


def test_practice_goes_on_after_a_wrong_answer(type_in):
    type_in(wrong_letter(GAME[0]), *correct_letters()[1:])
    assert main.practise(GAME) == (len(GAME) - 1, len(GAME))


def test_practice_has_no_lifelines_and_can_be_stopped(type_in, capsys):
    type_in(correct_letters()[0], "50", "q")
    assert main.practise(GAME) == (1, 1)
    assert "no lifelines" in capsys.readouterr().out


def test_the_game_goes_on_if_the_best_prize_cannot_be_saved(monkeypatch, type_in, tmp_path, capsys):
    monkeypatch.setattr(main, "BEST_FILE", tmp_path / "missing" / "best.txt")
    type_in("q", "", "q", "q")
    main.main()
    out = capsys.readouterr().out
    assert "could not be saved" in out
    assert out.count("You leave with") == 2


def test_the_answer_is_shown_after_quitting(type_in, capsys):
    type_in("q")
    main.play(GAME)
    assert f"The answer was {GAME[0]['answer']}." in capsys.readouterr().out


@pytest.mark.parametrize("prize, is_new", [(500_000, True), (450_000, False), (0, False)])
def test_only_a_better_prize_is_a_new_best(monkeypatch, type_in, best_file, capsys, prize, is_new):
    best_file.write_text("450000")
    monkeypatch.setattr(main, "play", lambda questions: prize)
    type_in("q")
    main.main()
    assert ("That is a new best!" in capsys.readouterr().out) == is_new


def test_help_in_a_practice_round_leaves_out_the_lifelines(type_in, capsys):
    type_in("help", "q")
    main.practise(GAME)
    out = capsys.readouterr().out
    assert main.PRACTICE_HELP in out
    assert "lifeline" not in out


def test_the_question_can_be_shown_again(type_in, capsys):
    type_in("again", "q")
    main.play(GAME)
    assert capsys.readouterr().out.count(GAME[0]["question"]) == 2


def test_options_removed_by_the_fifty_fifty_stay_away_when_the_question_is_shown_again(type_in, capsys):
    type_in("50", "again", "q")
    main.play(GAME)
    shown_again = capsys.readouterr().out.split(GAME[0]["question"])[2]
    assert sum(option in shown_again for option in GAME[0]["options"]) == 2


def test_the_question_can_be_shown_again_when_practising(type_in, capsys):
    type_in("again", "q")
    main.practise(GAME)
    assert capsys.readouterr().out.count(GAME[0]["question"]) == 2


def test_the_poll_is_drawn_as_bars(capsys):
    main.show_poll({"Paris": 75, "Rome": 25, "Oslo": 0})
    assert capsys.readouterr().out.splitlines() == [
        "Paris   75%  " + "█" * 15,
        "Rome    25%  " + "█" * 5,
        "Oslo     0%",
    ]


def test_practice_ends_with_the_questions_to_look_at_again(type_in, capsys):
    type_in(correct_letters()[0], wrong_letter(GAME[1]), "q")
    main.practise(GAME)
    review = capsys.readouterr().out.split("Questions to look at again:\n")[1]
    assert review == f"- {GAME[1]['question']} {GAME[1]['answer']}\n"


def test_practice_without_mistakes_has_nothing_to_look_at_again(type_in, capsys):
    type_in(*correct_letters())
    main.practise(GAME)
    assert "look at again" not in capsys.readouterr().out


def run_game(*arguments):
    """Start the game as a player would, with nothing to type."""
    command = [sys.executable, main.__file__, *arguments]
    return subprocess.run(command, capture_output=True, encoding="utf-8", stdin=subprocess.DEVNULL)


def test_the_command_explains_itself():
    result = run_game("--help")
    assert result.returncode == 0
    assert result.stdout.strip() == main.USAGE


def test_an_unknown_argument_is_refused():
    result = run_game("practise")
    assert result.returncode == 1
    assert result.stderr.strip() == main.USAGE


def test_one_level_can_be_practised():
    assert main.practice_questions([]) == QUESTIONS
    questions = main.practice_questions(["3"])
    assert questions
    assert {question["level"] for question in questions} == {3}


@pytest.mark.parametrize("arguments", [["0"], ["12"], ["three"], ["1", "2"]])
def test_levels_that_do_not_exist_are_refused(arguments):
    with pytest.raises(ValueError, match="from 1 to 11"):
        main.practice_questions(arguments)
