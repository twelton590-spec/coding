#. In your own words, descirbe what a class a property is. please wwrite your
# response as a string 

# 3. Create a student class fuction This function should create unique student
# object. Your class needs to have 4 proprties and 3 methods 
# once you created your claas, create 2 student objects. each 
# should be using a method from your class 



# 4. Create a video game character class fucntion. This function 
# should create a basic video game character object 
# The character can be inspired by fanatsy, game or sports game 
# your class needs to have 4 porperties and 3 methods.
# once you created your class, create 2 video game character object 
# each should be using a method from your class 







def studentclass(name, age, grade, studentid):
    class Student:
        def __init__(self, name, age, grade, studentid):
            self.name = name
            self.age = age
            self.grade = grade
            self.studentid = studentid
        def study(self):
            print(self.name + ' is studying')
        def attendclass(self):
            print(self.name + ' is attending class')
        def takeexam(self):
            print(self.name + ' is taking a exam')
    return Student(name, age, grade, studentid)

student1 = studentclass('King', 20, 'A', 1001)
student1.study()
studentclass('Queen', 21, 'B', 1002).attendclass()

















# create a video game character class function. this function
# should create a basic video game character object '

class VCG:
    def __init__(self, name, health, attack, defense):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense

    def attack_character(self, other):
        damage = max(0, self.attack - other.defense)
        other.health -= damage
        print(f"{self.name} attacks {other.name} for {damage} damage!")

    def defend_character(self):
        print(f"{self.name} is defending!")

    def is_alive(self):
        return self.health > 0 