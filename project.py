# PROJECT : QUIZ GAME# A simple MCQ quiz with scoring.# ✅ quiz_game.py
questions = {"1. What is the capital of India?": 
              { "a": "Mumbai", 
               "b": "New Delhi",
               "c": "Kolkata",
              "answer": "b"},
    "2. Which language is used for web apps?": 
    { "a": "Python",
      "b": "JavaScript", 
    "c": "HTML",
    "answer": "b"},
    "3. Who developed Python?": 
    { "a": "James Gosling",
     "b": "Guido van Rossum", 
    "c": "Dennis Ritchie",
      "answer": "b"}}

def start_quiz():
    score = 0
    for q, data in questions.items():
        print("\n" + q)
        for opt, val in data.items():
            if opt != "answer":
                print(f"{opt}) {val}")
        ans = input("Your answer: ").lower()
        if ans == data["answer"]:
            print("✔ Correct!")
            score += 1
        else:
            print("❌ Wrong!")
    print(f"\nYour Final Score = {score}/{len(questions)}")
    
start_quiz()
