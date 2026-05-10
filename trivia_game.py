#LIST OF QUESTIONS DONE
#STORE ANSWERS DONE
#RANDOMLY PICK QUESTIONS
#ASK THE QUESTIONS
#CHECK THE ANSWER
#KEEP TRACK OF SCORE
#OUTPUT FINAL SCORE

import random

CLEAR = "\033[2J" 
questions = {
    "what is the keyword to define a funtion in python?" : "def",
    "Which data type is used to store True or False values" : "boolean",
    "What is the correct file extention for python files" : ".py",
    "Which symbol is used to comment in python" : "#",
    "Which funtion is used to get input from a user" : "input",
    "What is the output of 2**3 in python?" : "8",
    "How do you start a for loop in python?" : "for",
    "What keyword is used to import a module in python?" : "import",
    "What does the len() funtion return?" : "length",
    "What is the result of 10 // 3 in python?" : "3"
}

def game():
    questions_list = list(questions.keys())
    total_questions = 5
    score = 0
    selected_questions = random.sample(questions_list,total_questions)
    
    for idx, question in enumerate(selected_questions):
        print(f'{idx + 1}. {question}')
        user_answer = input("Your answer: ").lower().strip()

        correct_answer = questions[question]
        if user_answer == correct_answer.lower():
            print("correct!\n")
            score += 1
        else:
            print(f"wrong. The correct answer is: {correct_answer}.\n")
    
    print(f'Your final score is {score}/{total_questions}.')
    if score == total_questions:
        print("You got full score. Great job!")
    elif score >= total_questions/2:
        print("Good Job!")
    else:
        print("Good try!")


game()