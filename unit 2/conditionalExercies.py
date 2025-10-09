def VotingCheck(age):
    if age >= 18:
        print("you can vote")
    else:
        print("you cannot vote")

def maxNumber(age):
    a = int(input("enter a number"))
    b = int(input("enter a number"))
    c = int(input("enter a number"))
    hiNumber = max (a , b, c)

    print(hiNumber)

    maxNumber(3)


    def movieTicket(age):
        age = int(input("how old are you"))
        if age <=13:
            print("yourricket is $10.00")
        elif age > 13 and age < 65:
            print ("your ticket is $15.00")
        else :
            print("your ticket is 12.00")
            movieTicket(3)
                