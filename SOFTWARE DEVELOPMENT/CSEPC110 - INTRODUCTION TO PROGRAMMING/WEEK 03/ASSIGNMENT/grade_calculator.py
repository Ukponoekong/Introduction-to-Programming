"""
Grade Calculator Program

Write a program that determines the letter grade for a course according to the following scale
"""

grade = float(input("\nWhat is your grade? "))

if grade >= 93:
    letter = "A"
elif grade >= 80:
    letter = "B"
elif grade >= 70:
    letter = "C"
elif grade >= 60:
    letter = "D"
else:
    letter = "F"   
        
#adding + or -
sign = ""

last_digit = grade % 10

if last_digit >= 7:
    sign = "+"
elif last_digit > 3:
    sign = "-"
else:
    sign = ""

#handle the A+

if grade >= 93:
    sign = ""

#handle F+ and F- grade
if grade == "F":
    sign = ""

print(f"\nYour letter grade is: {letter}{sign}")

if grade >= 70:
    print(f"\nCongratulations! you passed the class!")
else:
    print(f"\nStay focused and you will get it next time!")
print()