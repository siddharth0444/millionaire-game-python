from questions import PRIZES, QUESTIONS


def show_question(question):
    print(question["question"])
    for letter, option in zip("abcd", question["options"]):
        print(f"{letter}. {option}")


def play():
    for question, prize in zip(QUESTIONS, PRIZES):
        show_question(question)
        choice = int(input("Enter your answer. 1 for a, 2 for b, 3 for c, 4 for d\n"))
        if question["options"][choice - 1] == question["answer"]:
            print("Correct Answer")
        else:
            print(f"Incorrect, the correct answer was {question['answer']}")
            print("Better luck next time!")
            break
        print(f"You won {prize}")


if __name__ == "__main__":
    play()
