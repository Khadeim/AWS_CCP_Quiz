# quiz.py
import random
from questions import questions  # Import all questions

# Ask user if they want to pick a category or all questions
categories = sorted(set(q["category"] for q in questions))
print("Available categories:", ", ".join(categories))
chosen_category = input("Enter a category to revise or press Enter for all (exam): ").strip()

if chosen_category:
    selected_questions = [q for q in questions if q["category"].lower() == chosen_category.lower()]
    if not selected_questions:
        print("Category not found. Using all questions.")
        selected_questions = questions
else:
    selected_questions = questions

# Randomise the questions
random.shuffle(selected_questions)

#store score and track wronf answers for review 
score = 0
wrong_answers = []

print("\nStarting AWS Cloud Practitioner Quiz!\n")

for q in selected_questions:
    print(f"Category: {q['category']}")
    print(q["question"])
    for option in q["options"]:
        print(option)
    
    answer = input("Your answer (enter the number): ").strip()
    
    if answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The correct answer was {q['answer']}.")
        print(f"Explanation: {q['explanation']}\n")
        wrong_answers.append(q)

print(f"Quiz completed! Your final score is {score}/{len(selected_questions)}")

if wrong_answers:
    print("\nYou got these questions wrong:\n")
    for q in wrong_answers:
        print(f"Category: {q['category']} - {q['question']}")
        print(f"Answer: {q['answer']} - {q['explanation']}\n")