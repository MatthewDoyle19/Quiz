import random

import json
with open("/Users/bateman/Coding/Python/Projects/Quiez/questions.json", "r") as file:
    questions = json.load(file)
    
random.shuffle(questions)

for q in questions:
    random.shuffle(q["options"])
    
def run_quiz(questions):
    score = 0
    for q in questions:
        print(q["question"])
        for i, option in enumerate(q["options"], 1):
            print(f"{i}. {option}")
        
        # Input validation loop
        while True:
            answer = input("Please enter the number of your answer: ")
            try:
                answer_int = int(answer)
                if 1 <= answer_int <= len(q["options"]):
                    break  # valid input, exit loop
                else:
                    print(f"Please enter a number between 1 and {len(q['options'])}.")
            except ValueError:
                print("Please enter a valid number.")
        
        # Check answer
        if q["options"][answer_int - 1] == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer is: {q['answer']}\n")
    
    print(f"Your final score is: {score}/{len(questions)}")
    
    print ("Thank you for playing the quiz!")
    
        
if __name__ == "__main__":
    run_quiz(questions)