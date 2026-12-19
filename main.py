from questions import PRIZES, QUESTIONS


def show_question(question):
    print(question["question"])
    for letter, option in zip("abcd", question["options"]):
        print(f"{letter}. {option}")


def read_choice():
    """Ask until the player picks an option, and return its position from 0 to 3."""
    while True:
        choice = input("Your answer (a, b, c or d): ").strip().lower()
        if choice in ("1", "2", "3", "4"):
            return int(choice) - 1
        if choice in ("a", "b", "c", "d"):
            return "abcd".index(choice)
        print("That is not one of the options.")


def play():
    for question, prize in zip(QUESTIONS, PRIZES):
        show_question(question)
        choice = read_choice()
        if question["options"][choice] == question["answer"]:
            print("Correct Answer")
        else:
            print(f"Incorrect, the correct answer was {question['answer']}")
            print("Better luck next time!")
            break
        print(f"You won {prize}")


if __name__ == "__main__":
    play()
