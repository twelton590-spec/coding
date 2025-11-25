# create a function that will determine a person letter grade based on the number entered
def determine_Letter_Grade(grade):
    if grade >= 90:
        return 'A' 
    elif grade >= 80:
        return  'B'
    elif grade >= 70:
        return 'C'
    elif grade >= 60:
        return "D"
    else:
        return 'F'
#create a function that will convert kilogram into pounds
def kg_to_punds(kg):
    pounds = kg *2.20462
    return pounds

#Create a function that will go throough the list of school items and removes the following banned 
#items for the students backpack, 
# your function should print out the new revised list with the banned items removed
def remove_banned_items(school_items):
    banned_items = ['knife','gum','laser pointer','water gun']
    revised_List = [item for item in school_items if item not in banned_items]
    return revised_List
