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








import random 

class student:
	def __init__(self, age, school, name, in_uniform):
		self.age = age
		self.school = school
		self.name = name
		self.in_uniform = in_uniform
	
	def is_in_uniform(self):
		return self.in_uniform
	
	def get_age(self):
		return self.age
	
	def get_school(self):
		return self.school

student1 = student(20, 'college', 'Billy', False)

print(student1.name)

print(student1.is_in_uniform())




 








