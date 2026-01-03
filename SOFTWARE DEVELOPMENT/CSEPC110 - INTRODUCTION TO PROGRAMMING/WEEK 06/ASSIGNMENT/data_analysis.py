# Use while loop to ensure that data type entered is  an integer and the year is not outside the range, it will 
# display specific error messages and keep displaying untill the right input is entered. Also analysed the 
# dataset of early 21st century to obtain the average life expectancy from 2001 t0 2019

"""
Ukpono Ekong

W06 Project: Data Analysis

This project equipped one on how to use the major building blocks of programming, including 
variables, if-statements, loops, lists, and now files. Equipped with these tools, you can use 
them to solve real-world problems. This program to analyze a dataset containing information 
about life expectancies over the years throughout the countries of the world.

"""

entity = []

expectancy = []

years = []

user_input_year = []

user_input_expectancy = []

user_entity_input = []

user_input = ""

while user_input not in range(1950, 2020):
    try:
        user_input = int(input("\nEnter the year of interest: "))
        if user_input in range(1950, 2020):
            break
        print("Invaid input! Enter a valid year from these range (1950 - 2019) ")
    except ValueError:        
        print("Invaid input! Enter an integer from these range (1950 - 2019).")


# open the file with the "with" syntax to ensure that the file is automatically closed after the block of code.
with open("life-expectancy.csv") as life_expectancy:
   
    #use readline() method to read the heading of the file and asigned it to a variable.
    file_heading = life_expectancy.readline()

    #this skips the heading to the next one to avoid errors when the file is splitted
    next(life_expectancy)
    
    #loop through the data line by line
    for data in life_expectancy:

        #split the data into parts
        parts = data.split(",")

        entity.append(parts[0])

        code = parts[1]

        years.append(int(parts[2]))

        expectancy.append(float(parts[3]))

#overall maximum life expectancy from user year of choice
highest_entity = ""

highest_year = ""

highest_expectancy = -1

for i in range(0, len(expectancy)):
    life = expectancy[i]
    year = years[i]
    country = entity[i]

    if life > highest_expectancy:
        highest_expectancy = life
        highest_year = year
        highest_entity = country

#overall minimum life expectancy from user year of choice
lowest_expectancy = 1000

lowest_entity = ""

lowest_year = ""
    
for i in range(0, len(expectancy)):
    life = expectancy[i]
    year = years[i]
    country = entity[i]

    if life < lowest_expectancy:
        lowest_expectancy = life
        lowest_year = year
        lowest_entity = country

#create a list for user in put data
for i in range(0, len(years)):
    year = years[i]
    life = expectancy[i]
    country = entity[i]

    if year == user_input:
        user_input_year.append(year)
        user_input_expectancy.append(life)
        user_entity_input.append(country)

#maximum life expectancy from user year of choice
max_entity = ""

max_year = ""

max_expectancy = -1

sum = 0

for i in range(0, len(user_input_expectancy)):
    life = user_input_expectancy[i]
    country =  user_entity_input[i]

    if life > max_expectancy:
        max_expectancy = life
        max_entity = country

    sum += life

#minimum life expectancy from user year of choice
average = sum / len(user_input_expectancy)

min_entity = ""

min_year = ""

min_expectancy = 10000

for i in range(0, len(user_input_expectancy)):
    life = user_input_expectancy[i]
    country =  user_entity_input[i]

    if life < min_expectancy:
        min_expectancy = life
        min_entity = country

# analyisng 21st century data
early_21st_century_year = []

expectancy_in_21st_century = []


for i in range(2001, len(expectancy)):
    century_year = years[i]
    century_life = expectancy[i]

    if century_year > 2000:
        early_21st_century_year.append(century_year)
        expectancy_in_21st_century.append(century_life)

total = 0
for i in range(0, len(expectancy_in_21st_century)):
    century_life = expectancy_in_21st_century[i]
    century_year = early_21st_century_year[i]

    total += century_life

average_in_21st_century = total / len(expectancy_in_21st_century)



print(f"\nThe average life expectancy in the early 21st century was {average_in_21st_century:.2f}")
print(f"\nThe overall max life expectancy is: {highest_expectancy} from {highest_entity} in {highest_year}")
print(f"The overall min life expectancy is: {lowest_expectancy} from {lowest_entity} in {lowest_year}")

print(f"\nFor the year {user_input}:")
print(f"The average life expectancy across all countries was {average:.2f}")
print(f"The max life expectancy was in {max_entity} with {max_expectancy}")
print(f"The min life expectancy was in Mali with {min_expectancy}") 
print()