import random

from narwhals import lit

def scramblewordGame():
    wordPool = ["Pennsylvania", "north caroline", "congrats", "function"]
    print("Welcome to the word scarmbler game!")
    selectedWord = random.choice(wordPool)
    randomwordSelected = random.randint(0, 3)
    correctedword = wordPool[randomwordSelected]
    if randomwordSelected == 0:
        print(wordPool[0])
    elif randomwordSelected == 1:
        print(wordPool[1])
    elif randomwordSelected == 2:
        print(wordPool[2])
    else:
        print(wordPool[3])
    print("Correct word is:", correctedword)
    convertedwordSelection = list(correctedword)
    random.shuffle(convertedwordSelection)
    scramble = "-".join(convertedwordSelection)   

    print("Scrambled word is:", scramble)
    userGuess = input("Enter your guess: ")
    if userGuess == correctedword:
        print("Correct!")
    else:
        print("Incorrect")

def new_func1():
    attempts = 3
    return attempts

def new_func():
    attempts = new_func1() 
    while attempts:
        scramblewordGame()
        attempts -= 1

new_func()   

