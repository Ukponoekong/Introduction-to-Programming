
number = int(input("Please type the positive number "))

while number < 0:
    number = int(input("Please type the positive number "))

    print("Sorry, that is a negative number. Please try again.")

print(f"The number is {number}")

# looping with string
answer = ""

while answer != "yes":
    answer = input("May I have a piece of candy? ")
    answer = (answer.lower())
print("Thank you.")


# Use a for loop to iterate through this list one by one and display each item on its own line as follows:

colors = ["red", "blue", "green", "yellow"]

for color in colors:
    print(color)

# Use a for loop to display the numbers 1–8, one number on each line as follows:
print()

for i in range(1, 9, 1):
    print(i)

 #Use a for loop to display the even numbers (hint: count by two) 2–20, one number on each line as follows:
print()

for i in range(2, 21, 2):
        print(i)
    

"""
Activity Instructions

Write a program that asks the user for their favorite letter. Then, loop through a
 programmed word one letter at a time. If the letter in the programmed word is the user's 
 favorite, you'll first print it out as a capital letter, then later you will "hide" it. If 
 the letter is not their favorite you will print it out as a lower case letter.
"""

favourite_letter = input("\nWhat is your favourite letter ")
word = "altercation"
for letter in word:
    if letter.lower() == favourite_letter.lower():
        print("_", end="") #This is to replace the match letters from the user favourite word.
    else:
        print(letter.lower(), end="")
print()

