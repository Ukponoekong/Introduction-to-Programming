age = input("\nWhat is your age? ")
age = int(age) + 1
print(f"You will be {age} in your next birthday.")

egg_carton = input("\nWhat is the number of egg carton? ")
egg_carton = int(egg_carton) * 12
print(f"The total number of eggs is {egg_carton}.")

cookies = float(input("\nWhat is the number of cokies? "))
number_of_people =int(input(f"what is the number of people? "))
cookies_per_persons = (cookies / number_of_people)
cookies_per_persons = float(cookies_per_persons)
print(f"Each persons will get {cookies_per_persons:.2f} cookies.")
print() 

#formating string
cars = 3
people = 8

# The number of decimals needed is inserted in between " ." and "f"
people_per_car = people / cars
print(f"\nThere are {people_per_car:.1f} in each car")
print()

big_number = 12345678900

print(f"The big number is {big_number:,}")
print(f"\nThe big number is {big_number:_}")
print()

# Working with math liabrary
import math

radius = 5
area_of_circle = math.pi * (radius ** 2)

#math.ceil to round up the number
print(f"\nThe area is {math.ceil(area_of_circle)}")
print(f"\nThe area is {math.floor(area_of_circle)}")
print(f"\nThe exponential area is {math.exp(area_of_circle)}")

print()


#This is an example of how to convert the currency to a specific culture

#import locale library
import locale

#Value to be formatted 
money_value = 1245.60

#specific to the output languague needed: This is for Nigerian
currency_symbol = "NGN"
locale_value = "en-NG.UTF-8" 
print()

# Setting the local parameter and converting the value
locale.setlocale(locale.LC_ALL, locale_value)
money_formatted = locale.currency(money_value, grouping=True, symbol=currency_symbol)
print(money_formatted)
print()


#Formatting time

from datetime import datetime

#Value to be formatted
datetime_value = datetime.now()

# Specific to the output format
datetime_format = "%m/%d/%Y %H:%M"

# converts to get the value
datetime_formatted = datetime_value.strftime(datetime_format)
print(datetime_formatted)
print()


#converting from Fahrenheit to Celsius and vice versa
import math

farenheit = float(input("\nWhat is the temperature in farenheit? "))

#°C = (°F - 32) × 5/9

celsius = (farenheit - 32) * 5 / 9
celsius = float(celsius)
print(f"\nThe temperature in celsius is {celsius:.1f} degrees.")
print()