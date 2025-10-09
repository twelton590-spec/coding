# Nested Conditions = Conditions inside other conditions 
# statements within other statements

from itertools import count

from networkx import balanced_tree
from sklearn.metrics import balanced_accuracy_score


def sandwhicchstore():
    print("Welcome to the Ian 's sandwhich store")
    selection = input("Please select your main food item? ")
    print("1. meetball sandwhich")
    print("2. turkey sandwhich")
    print("3. honey turkey sanddwhich")
    print("4. baffalo chichecken")
    if selection == "1":
        print("You selected meatball sandwich.")
        print("What sides do you want?")
        print("fries")
        print("salad")
        print("chips")
        side = int(input())
        if side == 1:
           print("great meetball and fires")
        elif side == 2:
            print("great meetball and salad")
        elif side == 3:
            print("nice meeetball and chips")
        else:
            print("sorry we dont understand your side")

sandwhicchstore()

def atm():
    balance = 2000
    pin = 1234
    

userPin = input("Please type your bank number")
if userPin == bin:
        print("1 withdraw")
        print("2 despoait")
        print("3 check balance")
        selection = int(input("how much do you want to take out"))
        if count > balanced_tree:
            print("sorry, you dont have that muuch in your account")
        else: 
            newBalance = balance - amount # type: ignore
            print("sorry, you dont have that muuch in your account")
            print("your new balance is")
            print(newBalance) 


    






    