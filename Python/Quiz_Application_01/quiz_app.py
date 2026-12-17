# ================ Quiz Application - 01 ================ #

quizz = {
    "question_1": {
        "question": "1. What does type(10 / 2) return in Python?",
        "option": ["a) int", "b) float", "c) str", "d) bool"],
        "answer": "b",
    },
    "question_2": {
        "question": "2. Given nums = [10, 20, 30, 40], what is nums[-1]?",
        "option": ["a) 10", "b) 20", "c) 30", "d) 40"],
        "answer": "d",
    },
    "question_3": {
        "question": "3. What is the output of 2 + 3 * 4?",
        "option": ["a) 20", "b) 14", "c) 24", "d) 18"],
        "answer": "b",
    },
    "question_4": {
        "question": (
            "4. Which method safely fetches a value from a dictionary "
            "without raising a KeyError if the key is missing?"
        ),
        "option": ["a) .fetch()", "b) .find()", "c) .get()", "d) .lookup()"],
        "answer": "c",
    },
    "question_5": {
        "question": '5. What does 5 == "5" evaluate to in Python?',
        "option": ["a) True", "b) False", "c) TypeError", "d) None"],
        "answer": "b",
    },
}

total_question = len(quizz)
highest_score = 0

while True:
    score = 0

    for value in quizz.values():
        print(value["question"])

        for option in value["option"]:
            print(option)

        ans = input("Enter options from above (a/b/c/d): ").strip().lower()

        while ans not in ["a", "b", "c", "d"]:
            print("Please enter a valid input.")
            ans = input("Enter options from above (a/b/c/d): ").strip().lower()

        if ans == value["answer"]:
            score += 1
            print("Correct!")
        else:
            print("Incorrect.")

        print("Your Current Score:", score)
        print()

    print("=========== SCORE CARD ===========")
    print(f"Your Score is {score} out of {total_question}")

    if score >= 4:
        print("Excellent!")
    elif score >= 3:
        print("Good!")
    else:
        print("Good try! Do better with practice.")

    if score > highest_score:
        highest_score = score

    print("Your Best Score:", highest_score)

    percentage = (score / total_question) * 100
    print(f"Your Percentage: {percentage:.1f}%")
    print("==================================")

    choice = input("Do you want to play again? (yes/no): ").strip().lower()

    while choice not in ["yes", "no"]:
        print("Enter a valid input.")
        choice = input("Do you want to play again? (yes/no): ").strip().lower()

    if choice == "no":
        print("Thanks for playing!")
        break
