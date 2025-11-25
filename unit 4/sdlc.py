def add():
    num1 = int(input("please type in number"))
    num2 = int(input('Please type in ANOTHER number'))
    sum = num1 + num2 
    print(sum)
    bonusNum = input("would you like to add another number to the sum")
    if bonusNum == 'y': # type: ignore
        numx = int(input("please type in a number"))
        sum += numx
        print(sum)
        print(sum)