# Lists =  a collection system for storinhg and organizing multiple items 
# pieces of data 

# Lists SYntax (how it is written)
# when we want to create a list we first create a variable, and then 
# assign it to square brackets {}.

#{} = square brackets means list 


from numpy import number


shoppingList = { 'apples', 'bannanas , oranges , milk , eggs'}
   

print(shoppingList)

# IF we want to acess an item from a list we use the index system.
# we write the List variable name, then use the brackets and pass in the 
# number positoon.

# list are zero-based -indexed =; meaning the list count always starts at zero (0)

print(shoppingList(4)) 

trunkParrty = {'fan , mini-fridage','laptop , tv , air fryer"'}

def addItemForCollage(lsits):
    mewItem = input ("please add an item to your list")
    list.append(mewItem)
    print(list)

    addItemForCollageTrunkParty # type: ignore

    # Create a function that will remove an item from truck party list 
    # use w3schools to find a list method to help  you accomplidh this.

    def removeItemFromTrunkParty(Lists):
        itemToRemove = input("please type the item you want to remove")
        Lists.remove(itemToRemove)
        print(Lists)

        numbersList = [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,]

        def addAndSort(Nmmbers):
            numbersList.append(number)
            numbersList.sort()
            print(numbersList)

            addAndSort(numbeersList)

