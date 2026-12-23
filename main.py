import random
import sys
from pathlib import Path

from questions import PRIZES, QUESTIONS, SAFE_PRIZES

BEST_FILE = Path(__file__).with_name("best.txt")

USAGE = """Usage: python main.py             play for prizes
       python main.py practice    go through every question, without prizes
       python main.py practice 3  go through the questions of level 3"""

PROMPT = "Your answer (a, b, c or d, or help): "

HELP = """a, b, c, d  answer the question
50          remove two wrong options
poll        ask an audience of 100
phone       ask a friend
switch      get another question
prizes      see the prize ladder
again       see the question again
q           stop, and keep what you have won
You can use each lifeline (50, poll, phone and switch) once."""

PRACTICE_HELP = """a, b, c, d  answer the question
again       see the question again
q           stop, and see how many you got right"""

# What the player types for each lifeline, and its name
LIFELINES = {"50": "50:50", "poll": "audience poll", "phone": "phone a friend", "switch": "switch the question"}


def format_money(amount):
    """Write an amount the Indian way, so 100000 becomes ₹1,00,000."""
    digits = str(amount)
    groups = [digits[-3:]]
    digits = digits[:-3]
    while digits:
        groups.insert(0, digits[-2:])
        digits = digits[:-2]
    return "₹" + ",".join(groups)


def show_prizes(current):
    """List the prizes from the top down, marking the safe ones and the one being played for."""
    for prize in reversed(PRIZES):
        marker = ">" if prize == current else " "
        print(f"{marker} {format_money(prize)}{'  (safe)' if prize in SAFE_PRIZES else ''}")


def pick_question(level, asked=()):
    """Return a random question from a level, avoiding the ones already asked while there are others."""
    questions = [question for question in QUESTIONS if question["level"] == level]
    fresh = [question for question in questions if question["question"] not in asked]
    return random.choice(fresh or questions)


def pick_questions(asked=()):
    """Return one question for each prize."""
    return [pick_question(level, asked) for level in range(1, len(PRIZES) + 1)]


def shuffle_options(question):
    """Return a copy of the question with its options in a new order."""
    options = question["options"]
    return {**question, "options": random.sample(options, len(options))}


def show_options(options, left=None):
    """List the options, or only the ones still left after a 50:50."""
    for letter, option in zip("abcd", options):
        if left is None or option in left:
            print(f"{letter}. {option}")


def show_question(number, total, question, prize, safe, lifelines):
    print(f"\nQuestion {number} of {total}, for {format_money(prize)}")
    if safe:
        print(f"{format_money(safe)} is safe")
    if lifelines:
        print(f"Lifelines left: {', '.join(name for key, name in LIFELINES.items() if key in lifelines)}")
    print(question["question"])
    show_options(question["options"])


def fifty_fifty(question):
    """Return the two options left after removing two wrong ones."""
    wrong = [option for option in question["options"] if option != question["answer"]]
    return {question["answer"], random.choice(wrong)}


def audience_poll(question, left):
    """Return how many of 100 people vote for each option still left.

    Each person is three times as likely to pick the answer as any one wrong option,
    so the audience is usually right, but not always.
    """
    options = [option for option in question["options"] if option in left]
    weights = [3 if option == question["answer"] else 1 for option in options]
    votes = random.choices(options, weights, k=100)
    return {option: votes.count(option) for option in options}


def show_poll(poll):
    """Draw the votes as bars, one block for every five people."""
    width = max(len(option) for option in poll)
    for option, votes in poll.items():
        print(f"{option:{width}}  {votes:3}%  {'█' * round(votes / 5)}".rstrip())


def phone_a_friend(question, left):
    """Return the option a friend suggests, and whether they are sure of it.

    A sure friend is always right. An unsure one is guessing.
    """
    sure = random.random() < 0.6
    return (question["answer"] if sure else random.choice(sorted(left))), sure


def read_choice(help_text=HELP):
    """Ask until the player picks an option, and return its position from 0 to 3.

    Return "quit" to stop, a key of LIFELINES to use a lifeline, "prizes" to see the ladder,
    or "again" to see the question again.
    """
    while True:
        choice = input(PROMPT).strip().lower()
        if choice in ("1", "2", "3", "4"):
            return int(choice) - 1
        if choice in ("a", "b", "c", "d"):
            return "abcd".index(choice)
        if choice == "q":
            return "quit"
        if choice in LIFELINES or choice in ("prizes", "again"):
            return choice
        if choice == "help":
            print(help_text)
            continue
        print("That is not one of the options.")


def ask(question, prize, lifelines):
    """Return the question and the position of the option the player settles on, or "quit".

    The question is a different one if the player switched it.
    Lifelines are removed from the given set as they are used.
    """
    options = question["options"]
    left = set(options)
    while True:
        choice = read_choice()
        if choice == "quit":
            return question, choice
        if choice == "prizes":
            show_prizes(prize)
        elif choice == "again":
            print(question["question"])
            show_options(options, left)
        elif choice in LIFELINES:
            if choice not in lifelines:
                print(f"You have already used your {LIFELINES[choice]}.")
                continue
            lifelines.remove(choice)
            if choice == "50":
                left = fifty_fifty(question)
                show_options(options, left)
            elif choice == "switch":
                print(f"The answer was {question['answer']}. Here is another question:")
                question = shuffle_options(pick_question(question["level"], {question["question"]}))
                options = question["options"]
                left = set(options)
                print(question["question"])
                show_options(options)
            elif choice == "phone":
                suggestion, sure = phone_a_friend(question, left)
                opening = "I am sure it is" if sure else "I am only guessing, but maybe"
                print(f"Your friend says: {opening} {suggestion}.")
            else:
                show_poll(audience_poll(question, left))
        elif options[choice] not in left:
            print("The 50:50 removed that option.")
        else:
            return question, choice


def play(questions):
    """Play one game and return the prize money the player leaves with."""
    winnings = 0
    safe = 0
    lifelines = set(LIFELINES)
    for number, (question, prize) in enumerate(zip(questions, PRIZES), start=1):
        show_question(number, len(questions), question, prize, safe, lifelines)
        question, choice = ask(question, prize, lifelines)
        if choice == "quit":
            print(f"The answer was {question['answer']}.")
            return winnings
        if question["options"][choice] == question["answer"]:
            print(f"Correct Answer. {question['fact']}")
        else:
            print(f"Incorrect, the correct answer was {question['answer']}. {question['fact']}")
            print("Better luck next time!")
            return safe
        winnings = prize
        print(f"You have {format_money(winnings)}")
        if prize in SAFE_PRIZES:
            safe = prize
            print("This amount is now safe, even if you get a question wrong.")
    print("You answered every question. Congratulations!")
    return winnings


def practise(questions):
    """Ask every question without prizes or lifelines.

    Return how many were right, and how many were answered before the player stopped.
    """
    right = 0
    answered = 0
    missed = []
    for number, question in enumerate(questions, start=1):
        print(f"\nQuestion {number} of {len(questions)}")
        print(question["question"])
        show_options(question["options"])
        while isinstance(choice := read_choice(PRACTICE_HELP), str) and choice != "quit":
            if choice == "again":
                print(question["question"])
                show_options(question["options"])
            else:
                print("There are no lifelines or prizes when practising.")
        if choice == "quit":
            break
        answered += 1
        if question["options"][choice] == question["answer"]:
            right += 1
            print(f"Correct Answer. {question['fact']}")
        else:
            missed.append(question)
            print(f"Incorrect, the correct answer was {question['answer']}. {question['fact']}")
    if missed:
        print("\nQuestions to look at again:")
        for question in missed:
            print(f"- {question['question']} {question['answer']}")
    return right, answered


def practice_questions(arguments):
    """Return the questions to practise: every one, or those of the level given, such as ["3"].

    Raise ValueError if there is no such level.
    """
    if not arguments:
        return QUESTIONS
    questions = [question for question in QUESTIONS if [str(question["level"])] == arguments]
    if not questions:
        raise ValueError(f"The level must be a number from 1 to {len(PRIZES)}")
    return questions


def load_best():
    """Return the best prize from earlier games, or None if there isn't one."""
    try:
        return int(BEST_FILE.read_text())
    except (OSError, ValueError):  # no file yet, or not a number in it
        return None


def save_best(prize):
    """Remember the best prize for the next time, if the file can be written."""
    try:
        BEST_FILE.write_text(str(prize))
    except OSError:
        print("Your best prize could not be saved.")


def main():
    best = load_best()
    if best:
        print(f"Welcome back! Your best prize is {format_money(best)}")
    asked = set()
    while True:
        questions = pick_questions(asked)
        asked.update(question["question"] for question in questions)
        winnings = play([shuffle_options(question) for question in questions])
        print(f"You leave with {format_money(winnings)}")
        if best is not None:
            print(f"Your best so far is {format_money(max(best, winnings))}")
        if best is not None and winnings > best:
            print("That is a new best!")
        if best is None or winnings > best:
            best = winnings
            save_best(best)
        if input("\nPress Enter to play again, or q to quit: ").strip().lower() == "q":
            break


if __name__ == "__main__":
    try:
        if sys.argv[1:] in (["-h"], ["--help"]):
            print(USAGE)
        elif sys.argv[1:2] == ["practice"]:
            questions = practice_questions(sys.argv[2:])
            right, answered = practise([shuffle_options(question) for question in questions])
            print(f"\nYou got {right} of {answered} questions right")
        elif sys.argv[1:]:
            sys.exit(USAGE)
        else:
            main()
    except ValueError as error:
        sys.exit(str(error))
    except (KeyboardInterrupt, EOFError):
        print("\nGame ended. Thanks for playing!")
