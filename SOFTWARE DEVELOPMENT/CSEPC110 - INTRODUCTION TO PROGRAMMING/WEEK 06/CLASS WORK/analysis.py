people = [
    "Stephanie 36",
    "John 29",
    "Emily 24",
    "Gretchen 54",
    "Noah 12",
    "Penelope 32",
    "Michael 2",
    "Jacob 10"
]

#Iterate through the list and display each string to the screen.
youngest_name = ""

youngest_age = 9999

eldest_name = ""

eldest_age = -99999

for data in people:
   
    #Split the string into a name and age and print them to the screen.
    part = data.split()

    #Split the string into a name and age and print them to the screen.
    name = part[0]

    age = int(part[1])

    if age < youngest_age:

        youngest_age = age

        youngest_name = name
    
    if age > eldest_age:
        eldest_age = age

        eldest_name = name

print(f"\nThe eldest person is: {eldest_name} with an age of {eldest_age}")
print(f"The youngest person is: {youngest_name} with an age of {youngest_age}")
print()

