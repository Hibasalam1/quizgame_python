# PROJECT 1: QUIZ GAME
# A simple MCQ quiz with scoring.

# ✅ quiz_game.py
questions = {
    "1. What is the capital of India?": 
    {
        "a": "Mumbai",
        "b": "New Delhi",
        "c": "Kolkata",
        "answer": "b"          # correct option key for this question
    },
    "2. Which language is used for web apps?":
    {
        "a": "Python",
        "b": "JavaScript",
        "c": "HTML",
        "answer": "b"          # correct option key
    },
    "3. Who developed Python?": 
    {
        "a": "James Gosling",
        "b": "Guido van Rossum",
        "c": "Dennis Ritchie",
        "answer": "b"          # correct option key
    }
}

def start_quiz():              # define a function named start_quiz
    score = 0                  # initialize score counter

    for q, data in questions.items():   # loop over question text (q) and its data dict (data)
        print("\n" + q)                # print a blank line then the question text
        for opt, val in data.items():  # loop over option keys and values in the data dict
            if opt != "answer":        # skip the "answer" key when printing options
                print(f"{opt}) {val}") # print option letter and text, e.g. "a) Mumbai"

        ans = input("Your answer: ").lower()  # read user input and convert to lowercase

        if ans == data["answer"]:      # compare user input to correct answer stored in data
            print("✔ Correct!")
            score += 1                # increment score when correct
        else:
            print("❌ Wrong!")         # show wrong message when not equal

    print(f"\nYour Final Score = {score}/{len(questions)}")  # print final score out of total questions

start_quiz()  # call the function to run the quiz
