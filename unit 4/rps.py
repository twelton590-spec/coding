"user should be able to choose between rock , paper , and scissor"
"despending on their selction, they can either win , lose or , tie"

"Rounds should go up to 4, if tied go into sudden death math"

"if a player wins, you can take awaya a win from the opponent"
"- could add it yours"

"if you win 3 straight its an automatic win"


"we could use strings to represents each option and position inegers for the openet fot the 'selection'"
"example input 1 for rock . input 2 dor structure, input 3 for paper"

'we can use a cpmparsion operator to compare who won more rounds.'
'the person who won more rounds, wins.'

"we can use a loop to keep the game going until someone wins" 

"we can use functions to organize the code better" 


'2 we can use a comparsion operator to compare who won more rounds.'
'the person who won more rounds, wims'
"analysis = essay"


"3. we can use a loop to keep the game going until someone wins"
"analsis = essay"


'4 is function user gets 3 wins consecutively they automatically win'
"analysis = medium"

# design 
# plan for how many program will "flow; essentitally, how the program will work
# use the porgram step-by-step

'step. 1 welcome the user to the game'
'step. 1 show user chocies betwween rock, paper, scissor' 
'step 3 get user input for their choice'
"step 4 generate a random choice for the computer"
"step 5 compare user choice and computer choice to determine winner of the round"
"step 6 determe and the user / player if they won , lost or tied the nround"
"step 7 keep track of the score for both user and computer"
"step 8 repeat step 2-7 unti one player win 4 rounds or user gets 3 wins consecutively"


# development 
 
from random import choice

def rps_game():
    print('welcome to rock, paper, sissor game!')
    print('Please choose one of the following options:')
    print('enter p to start game')
    print('enter r to see the rules')
    selection = input()
    if selection == 'p':
        print('the game is starting')
        options = ['rock', 'paper', 'scissor']
        choiceUser = input('please make selection: r for rock, p for paper, s for scissor: ')
        if choiceUser == 'r':
            user_choice = 'rock'
        elif choiceUser == 'p':
            user_choice = 'paper'
        elif choiceUser == 's':
            user_choice = 'scissor'
        else:
            print("Invalid selection.")
            return

        computer_choice = choice(options)
        print(f'You chose: {user_choice}')
        print(f'Computer chose: {computer_choice}')

        if user_choice == computer_choice:
            print('It\'s a tie!')
        elif (user_choice == 'rock' and computer_choice == 'scissor') or \
             (user_choice == 'paper' and computer_choice == 'rock') or \
             (user_choice == 'scissor' and computer_choice == 'paper'):
            print('You win!')
        else:
            print('You lose!')
    elif selection == 'r':
        print('Rules: Choose rock, paper, or scissor. Rock beats scissor, scissor beats paper, paper beats rock.')
    else: 
        print("Sorry, we didn't understand your entry, please try again")

rps_game()



















