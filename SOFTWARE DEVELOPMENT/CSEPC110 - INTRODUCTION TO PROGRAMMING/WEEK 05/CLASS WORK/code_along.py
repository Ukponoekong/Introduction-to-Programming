"""
Author: Ukpono Ekong

Program Requirements
Ask the user for a series of numbers, and append each one to a list. Stop when they enter 0.

Once you have a list, have your program do the following:

1. Compute the sum, or total, of the numbers in the list.

2. Compute the average of the numbers in the list.

3. Find the maximum, or largest, number in the list.
"""

print("\nEnter a list of numbers, type 0 when finished.")

numbers = []

total_number = -1

number_count = 0

#while loop to keep loopng till user input is equal to 0.
while total_number != 0:

    total_number = float(input("\nWhat is the number: "))
    if total_number != 0:
        numbers.append(total_number) #Add user inpput to the empty list
        number_count += 1 #checks the list lenth
        
for number in numbers:
    total_number += number # To get the sum in the list

#finding average in the list
average = total_number / number_count

#To get the maximum number
for number in numbers:
    highest = -99999999999
    number > highest
    highest = number

print(f"\nThe sum is: {total_number}")
print(f"The average is: {average:.2f}")
print(f"The largest number is: {highest}")
print()

#approaching the same problem with different method

number_list = []
 
user_number = -1

print("\nEnter a list of numbers, type 0 when finished.")

#while loop to keep loopng till user input is equal to 0.
while user_number != 0:

    user_number = float(input("\nEnter number: "))
    if user_number != 0:
        number_list.append(user_number) #Add user inpput to the empty list

sum = 0
for i in range(0, len(number_list)): # This uses indexing toget the sum
    sum += number_list[i]

#use len function to get the length of the list
list_length = len(number_list)
average = sum / list_length

#This uses indexing to get the maximum number
maximum_number = -9999999999999999999
for i in range(0, len(number_list)):
    if number_list[i] > maximum_number:
        maximum_number = number_list[i]

#This uses indexing toget the lowest number
lowest_number = 999999999999999999999999
for i in range(0, len(number_list)):
    if number_list[i] < lowest_number and number_list[i] > 0:
        lowest_number = number_list[i]
    
print(f"\nThe sum is: {sum}")
print(f"The average is: {average}")
print(f"The largest number is: {maximum_number}")
print(f"The lowest positive number is: {lowest_number}")
print(f"The numbers in the list are: {number_list}")
print()

