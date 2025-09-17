# Functions - a Functions is a set of code intructions 
# for a computer to follow.

# a function comes in 2 phases 

# a phase 1: function definiton 
#we describing the intruction on what we want.
#this codee to do it only runs when we call it.

def example():
    print('good moring')

def example2():
    print('good day')

# phase 2: functions call/invocation
#when we are ready to use a function,
#we write to use it 

def math():
    a = input('enter a number:')
    b = 10
    print(a + b)

# functions Synatx (rules of its wriiten)
#functions gave 2 phase: functions defitions and
# not the action

def example():
     print('good morning') #1 intructuins print good morning 
# phase 2: function call
#once we have defition, we can now run the intrucions 
#by wrirtting the function name.
example()

#we indent to inform the computer that we are about to write 
# code intructions, if we don', we will get an error


#create a funtions that calucates 2 unqiue user inputted numbers 

def calucate(): 
  a= input('pleazse eneter a number:')
  b = input ('Please enerter another number')
  print(int(a)-int(b))
  print(int(a)+ int(b))
  print(int(a)- int (b))


  
  print(a = b)
  calucate()
 