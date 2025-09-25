# conditional statmeants = Code that has a set of  
# different outcomes based on the data that gives 

# Conditional syntax = if / else 
weather = input("Whats the weather like today ?")
#Else = the defult/ exit. The thing that happens 
#when our condition is NOT satisfied 
if weather == 'sunny':
    print("its gonna be nice out. Wear shorts")
elif ('weather == rainy'):
    print("Remeber to bring a umbrella")

elif (weather == 'cold'):
    print("make sure to wear a warm coat")
else:
  print("Have a good day.")


if password == '12345': # type: ignore

    print("You are loggede in succsessfully")
    # else:
    #print ("Your passord is incorrect try again")# to it. 

down = input(" what dowm is it")
yards = input("how many yards to go")


if down == 3 and yards < 5:
    print ("run the ball")
    print ("punt")



if down == 1 and yards < 10:
    print("run the ball")
elif yards > 10:
    print ("pass the ball")

else:
    print ("punt the ball")

if down == '4' and int(yards) > 5:
    print('start a new drive')

age = int(input("how old are you?"))
if age >= 4 and age <= 16:
    print("you can drive a car")
elif age > 16 and age <= 18:
    print("you can drive a car")

elif age > 18 and age <= 21:
    print ("you can drive")
    

    

def permitcheck(age):
    if age >= 16:
        print("Congrats you can begin Learning to drive")
    else:
        print("sorry you are not old enough to drive")

permitcheck(16)



def gradecheck(grade):
    if grade >= 70:
        print("you got an A")
    elif grade >= 80 and grade < 90:
        print ("you got a B")
    else:
        new_func()

def new_func():
    print("you passsed the class")
gradecheck(85)
print ("end of program")




        