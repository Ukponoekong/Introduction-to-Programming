'''
Comparing strings

Author: Ukpono Ekong

Write a program that asks the user for two integers.
Then, write three separate if/else statements as follows:
'''
first_number = int(input("\nWhat is the value of integer one? "))

second_number = int(input("What is the value of integer two? "))
print()

if first_number > second_number:
    print("The first number is greater.")
else:
    print("The first number is not greater.")

if first_number == second_number:
    print("The numbers are equal.")
else:
    print("The numbers are not equal.")

if second_number >first_number:
    print("The second number is greater.")
else:
    print("The second is not greater.")
print()

#Comparing Strings: Have the program ask the user for their favorite animal.

favourite_animal = input("What is your favorite animal? ")
favourite_animal = str(favourite_animal)

if favourite_animal.lower() == "eagle":
    print("\nThat's my favorite animal too!")
else:
    print("That one is not my favorite.")
print()


# Checking multiple options to determine the correct actions

"""
Calculating a Canadian discoount
1. if the province is Alberta or Nunavut charge 5%
2. If the province is Ontario charge 13%
"""

country = input("\nWhat is the name of your country? ")

if country.lower() == "canada":
    
    province = input("\nwhich province/state are you? ").capitalize()
    if province in ("Alberta", "Nunavut", "Yunkun"):
        tax = 0.05
    elif province == "Ontario":
        tax = 0.13
    else:
        ax = 0.15
else:
    tax = 0
print("\nYour tax is" + " " + str(tax) + "%")
print()

# USING "AND" AS CONDITIONAL STATEMENT AND BOOLEAN FLAG
# AND is only executed if the two conditions are true

student_score = 97
average_performance = 93

if student_score >= 95 and average_performance >= 90:
    honour_roll = True 
else:
    honour_roll = False
if honour_roll:
    print("Congralations!")
if not honour_roll:
    print("Try again next time.")
    