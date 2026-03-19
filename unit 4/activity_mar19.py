
# 1. In your own words, what is the difference between a python class and a python object?
# Please write your resonse as a string data type. 

# 2. In your own words, what is a object property and and object method? Please
# write your response as a string data type.

# 3. Create a unique python class. Your class should have 5 properties and 3 mtethods. 
# each method should do one of the following; 
# 1 method must do some type of operation with data; an arithmetic, logical, or comparison operation
# 1 method must take in a parameter and do some operation on the parameter
# 1 method must do some type of conditional (if/else) logic. 




from enum import unique
import networkx
from sympy import python


# The difference between a python class and a python object is that a class is a blueprint or template.
# for creating objects, while an object is an instance of a class. 
# A class defines the properties and methods that an object can have, while an object is a specific instance of that class with its own unique values for those properties.

class car:
    def __init__(self, make, model, year, color, mileage):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.mileage = mileage
    def drive(self, distance):
        self.mileage += distance
        return self.mileage
    def repaint(self, new_color):
        self.color = new_color
        return self.color
    def is_old(self):
        if self.year < 2000:
            return True
        else:
            return False     