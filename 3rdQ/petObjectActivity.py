# Create a pet animal class functiom
# The class should have 4 properties and 4 methods 
# Then create 3 pets object. Each pet should have unique 
# properties and use at least 1 method.


class pet:
    def __init__(self, name, species, age, color):
        self.name = name
        self.species = species
        self.age = age
        self.color = color

        def eat(self):
            return f"{self.name} is eating."
        def sleep(self):
            return f"{self.name} is sleeping."
        def play(self):
            return f"{self.name} is playing."
        pet1 = pet("buddy", "dog", 3, "brown")
        pet2 = pet("whiskers", "cat", 2, "orange")
        pet3 = pet("nemo", "fish", 1, "blue")
        
        print(pet1.eat())
        print(pet2.sleep())
        print(pet3.play())
        
        
    