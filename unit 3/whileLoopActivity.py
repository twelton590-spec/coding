from sympy import I


def numberLoop():

      numberinput = input ("please enter a number:")








      while numberinput != 'quite':
            numberLoop.append(numberinput)
            print(numberLoop)
            print("code is working- able to enter number")


      numberInput = input ("please enter a number")
print('loop has endes')
print('code is working 4$4')

numberLoop()

i = 1
while i < 10: 
      print(i)
      print("beginning of story")
      x= input ("type something")
      print ('middle of story')
      y= input ("type something else")
      print(' end of story')
      z= input ('write 1 more time')
      i += 1 
      print (i)


# create a function 
# print a List of number based on use input'
# user number are added to a list 
# loop stops when the user enters quit 

def numberListLoop():
    numberList = []
    userNumber = input ("Type in a number:")
    while userNumber != "quite":
        newNumber = int(userNumber)
        numberList.append(newNumber)
        print(numberList)
        userNumber = input ("Type in a number:")
    print("Loop has stopped.")


numberListLoop()       

"""
A placeholder function for demonstrating the use of while loops.
Currently, this function does not implement any functionality.
"""
def whileLoop():
     pass 




#function 
#loop



def numberGuessingGame():                                              
      correctNumber = 7
      userGuess = input("please guess a number")
      while userGuess != int(input("please guess a number:")):
           if userGuess . correctnumber: 
            print("your guess is too low")
           else:
                print("your guess is too high.")
                userGuess + int("please guess a number")
                              
      else: 
             print('you guessed the correct number!')
      numberGuessingGame()  


def tf():
     for x in range(3):
          print("true or false: 3 is greater than 2") 
          answer = input()
          if answer != 'true':  # pyright: ignore[reportUndefinedVariable]
               print('wrong try again')
      










# looping through string
word = 'python'
for letter in word:
     print(letter)
     if letter == "p":
          print('old you mean paper?')
      
      
  
          









          #looping through lists number 
          shoppingPrics =[3.00 , 5.40 , 7.20 , 9.00]
          total = 0 
          for items in shoppingPrics:
               total += items 

print (total)


studentBody = ['a' , 'b' , 'c']
present = []
tardy = []
absent = []
for student in  studentBody:
     # if scammed in add to present list 
     # else add to absent list
     print ('')
          
     