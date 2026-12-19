from questions import PRIZES, QUESTIONS, SAFE_PRIZES


def format_money(amount):
    """Write an amount the Indian way, so 100000 becomes ₹1,00,000."""
    digits = str(amount)
    groups = [digits[-3:]]
    digits = digits[:-3]
    while digits:
        groups.insert(0, digits[-2:])
        digits = digits[:-2]
    return "₹" + ",".join(groups)


def show_question(number, question, prize):
    print(f"\nQuestion {number} of {len(QUESTIONS)}, for {format_money(prize)}")
    print(question["question"])
    for letter, option in zip("abcd", question["options"]):
        print(f"{letter}. {option}")


def read_choice():
    """Ask until the player picks an option, and return its position from 0 to 3.

    Return "quit" if the player would rather stop.
    """
    while True:
        choice = input("Your answer (a, b, c or d, or q to quit): ").strip().lower()
        if choice in ("1", "2", "3", "4"):
            return int(choice) - 1
        if choice in ("a", "b", "c", "d"):
            return "abcd".index(choice)
        if choice == "q":
            return "quit"
        print("That is not one of the options.")


def play():
    """Play one game and return the prize money the player leaves with."""
    winnings = 0
    safe = 0
    for number, (question, prize) in enumerate(zip(QUESTIONS, PRIZES), start=1):
        show_question(number, question, prize)
        choice = read_choice()
        if choice == "quit":
            return winnings
        if question["options"][choice] == question["answer"]:
            print("Correct Answer")
        else:
            print(f"Incorrect, the correct answer was {question['answer']}")
            print("Better luck next time!")
            return safe
        winnings = prize
        print(f"You have {format_money(winnings)}")
        if prize in SAFE_PRIZES:
            safe = prize
            print("This amount is now safe, even if you get a question wrong.")
    print("You answered every question. Congratulations!")
    return winnings


if __name__ == "__main__":
    print(f"You leave with {format_money(play())}")
