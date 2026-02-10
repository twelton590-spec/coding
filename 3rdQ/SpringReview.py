def discount ():
    itemPrice = float(input("please enter the item price."))
    if itemPrice >= 50 and itemPrice <= 75:
        discount = .25
        sum = itemPrice * discount
        total = itemPrice - sum
        print("this is your final total " + str(total))
    elif itemPrice > 75:
        discount = .50
        sum = itemPrice * discount
        total = itemPrice - sum
        print("this is your final total " + str(total))
    else: 
        print('sorry, you do not qualify for a discount')


discount()






