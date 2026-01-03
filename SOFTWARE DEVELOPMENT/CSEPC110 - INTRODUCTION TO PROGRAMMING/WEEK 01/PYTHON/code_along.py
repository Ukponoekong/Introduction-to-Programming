""" 
W01 Code-along Activity: ID Badge Generator

Author: Ukpono Ekong

This is a code-along activity with our instructor to display
Id badge of either student or drivers license in a special format.
This program is to create a properly formatted ID badge.
"""
print("Please enter the following information:")

#This print a blank space
print()

first_name = input("First name: ")
last_name = input("Last name: ")
email_address = input("Email address: ")
phone_numbr = input("Phone number: ")
job_title = input("Job title: ")
ID_Number = input("ID number: ")

# line \n is used to make a blank line
print("\nThe ID card is:")
print("------------------------------------")
print(f"{last_name.upper()}, {first_name.capitalize()}")
print(f"{job_title.title()}")
print(f"ID: {ID_Number.lower()}")
print()
print(f"{email_address.lower()}")
print(f"{phone_numbr}")
print("-" * 36)
