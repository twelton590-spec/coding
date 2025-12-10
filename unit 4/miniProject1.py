# Build a simple Python quiz program that presents users with 5 multiple-choice questions; for each question the user inputs their selection from the list of options.
import code


def quiz():
    questions = []
    questions.append({"question": "What is 2+2?", "options": ["3", "4", "5"], "answer": "4"})
    questions.append({"question": "What is the capital of France?", "options": ["London", "Berlin", "Paris"], "answer": "Paris"})
    questions.append({"question": "What is the largest plant on earth?", "options": ["redwood", "sequoia", "giant sequoia"], "answer": "giant sequoia"})
    questions.append({"question": "What is the smallest country in the world?", "options": ["Vatican City", "Monaco", "Nauru"], "answer": "Vatican City"})
    questions.append({"question": "Which planet is known as the Red Planet?", "options": ["Earth", "Mars", "Jupiter"], "answer": "Mars"})

    new_func(questions)

def new_func(questions):
    for q in questions:
        print(q["question"])
        for option in q["options"]:
            print(f"  - {option}")
        user_answer = input("Your answer: ")
        if user_answer == q["answer"]:
            print("Correct!")
        else:
            print(f"Incorrect. The answer is {q['answer']}")
            
            

 





def new_func1(quiz):
    print("what dose a float do in python?")
    quiz()
    print("what is the purpose of a loop in python?")
    quiz()
    print("how do you define a functioni in python?")
    quiz() 
    print("how do you import a module in python?")

new_func1(quiz)