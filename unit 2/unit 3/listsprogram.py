from operator import add


food = ['hambuger', 'salad' , 'apples' , 'fries']

print(food[0]) # first item in the lists 
print(food[3]) # last item in the lists

# replace an item in the lists with a new item the
# prevous index positoon


food.pop(2) # remove item at specified locations
print(food)
food.insert(2,'vegan bueger')
print(food)# adds item at specified locations 


def addItem():
    print("moring, what do you want for breakfast")
    time = input('what time of day is it?')
    if time == 'morning':
        food.append('pancakes')
        print(food)
    elif time == 'afternoon':
        food.append('sandwhich')
        print(food)
    elif time == 'evening':
        food.append('steak')
        print(food)
    else:
        print('not a vaild time')
        addItem()
  
        
