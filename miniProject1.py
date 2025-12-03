# Build a simple Python quiz program that presents users with 5 multiple-choice questions; for each question the user inputs their selection from the list of options.
def quiz():
    questions = []
    questions.append(("what is the capital of France?", ['A. Paris', 'B. London', 'C. Berlin', 'D. Rome'], 'A'))
    questions.append(("what is 2 + 2?", ['A. 3', 'B. 4', 'C. 5', 'D. 22'], 'B'))
    questions.append(("which is the largest planet in our solar system?", ['A. Earth', 'B. Mars', 'C. Jupiter', 'D. Venus'], 'C'))
    questions.append(("what is Python primarily used for?", ['A. Building houses', 'B. Programming', 'C. Cooking', 'D. Painting'], 'B'))
    questions.append(("what color is the sky on a clear day?", ['A. Blue', 'B. Green', 'C. Red', 'D. Yellow'], 'A'))

    score = 0 
    for question, options, correct_answer in questions:
        print(question)
        for option in options:
            print(option)
            answer = input("Please enter your answer (A, B, C, or D):")
            if answer. upper() == correct_answer:
                score += 1
                print("correct!")
            else:
                print("wrong!")
                print("the correct answer is", correct_answer)
                print()
                print("your final score is", score, "but better luck next time!")
                print("your fina score is ", score, "out of", len(questions)) 


                