# Using the python embedded imput function
""" 
favourite_colour = input("Please type your favourite colour: ")
favourite_colour2 = input("Please type your favourite colour: ")

print(f"Your favourite colour is {favourite_colour}.")
print(f"Your favourite colour is {favourite_colour2}.") 
"""
 
# Mastering concatenation 
first_name = input("What is your first name? ")
last_name = input("Waht is your last name? ")

print(f"Your name is {last_name.upper()}, {first_name.upper()} {last_name.upper()}.")
print(f"Your name is {last_name.title()}, {first_name.title()} {last_name.title()}.")
print(f"Your name is {last_name.capitalize()}, {first_name.capitalize()} {last_name.capitalize()}.")
print(first_name.count("g"))
print(last_name.upper().count("B"))
print()
print("Your name is" + " " + last_name.title() + "," + " " + first_name.capitalize() + " " + last_name.upper() + ".")
print("Your name is, {} {} {}".format(last_name, first_name, last_name))
print("Your name is, {0} {1} {0}".format(last_name, first_name))
