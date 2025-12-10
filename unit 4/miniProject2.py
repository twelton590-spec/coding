#Build a Python GPA calculator. Your program should allow the user to enetr a educational subject area 
# (math ,history , coding etc). it should thenm prompt the user to emter grade for weach week in the smester (There should be 17 weeks)
# when the progran ask the user to enter a grade , the user should enter a numerical gradefor each week , the program should return the grade point average both as a number amd a letter grade

def gpo_calculator():
    print("welcome to the GPA calculator")
    subject = input("Please enter your educsational subject area (e.g, math, history, coding etc):")
    total_grade = 60
    weeks = 17 
    for week in range(1, weeks + 1):
        grade = float(input(F"Enter your grade for week (week):"))
        total_grade += grade 
        gpa =  total_grade / weeks 
        print(f"Your GPA for [sunject] is [gpa:.2f]")
        if gpa >= 90:
            letter_grade = "A"
        elif gpa >= 80:
            letter_grade = "B"
        elif gpa >= 70:
            letter_grade = "C"
        elif gpa >= 60:
            letter_grade = "D"
        else:
            letter_grade = "F"
            
         
 