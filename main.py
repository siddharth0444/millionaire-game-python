from questions import PRIZES, QUESTIONS

for question, prize in zip(QUESTIONS, PRIZES):
    options = question["options"]
    print(question["question"])
    for letter, option in zip("abcd", options):
        print(f"{letter}. {option}")

    # Check whether the answer is correct or not
    choice = int(input("Enter your answer. 1 for a, 2 for b, 3 for c, 4 for d\n"))
    if options[choice - 1] == question["answer"]:
        print("Correct Answer")
    else:
        print(f"Incorrect, the correct answer was {question['answer']}")
        print("Better luck next time!")
        break
    print(f"You won {prize}")
