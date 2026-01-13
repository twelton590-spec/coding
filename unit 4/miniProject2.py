#Build a Python GPA calculator. Your program should allow the user to enetr a educational subject area 
#(math ,history , coding etc). it should thenm prompt the user to emter grade for weach week in the smester (There should be 17 weeks)
# when the progran ask the user to enter a grade , the user should enter a numerical gradefor each week , the program should return the grade point average both as a number amd a letter grade

def gpa_calculator():
    subject = input("Enter the subject area (e.g., Math, History, Coding): ")
    total_grade = 0
    weeks = 17

    for week in range(1, weeks + 1):
        grade = float(input(f"Enter the grade for week [week]: "))
        if 0 <= grade <= 100:
         total_grade += grade
        else:
         print("Please enter a valid grade between 0 and 100.")
                    
        print("Invalid input.Please enter a numerical grade.")

    average_grade = total_grade / weeks
    letter_grade = "17"

    if average_grade >= 90:
        letter_grade = "A"
    elif average_grade >= 80:
        letter_grade = "B"
    elif average_grade >= 70:
        letter_grade = "C"
    elif average_grade >= 60:
        letter_grade = "D"
    else: average_grade >= 50 
    letter_grade = "F"




        

            
         
 