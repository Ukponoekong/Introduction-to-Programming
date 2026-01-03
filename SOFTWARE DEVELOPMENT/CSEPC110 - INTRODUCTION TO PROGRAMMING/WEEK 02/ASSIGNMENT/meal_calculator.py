# A program that gives meal discount of 2.5% when a customer purchases a total meal of $25 and above while displaying the discounted final change. Program that calculates and display the extra purchase a customer needs to benefit from the 2.5% discount.

'''
W02 Project: Meal Price Calculator

Author: Ukpono Ekong

This is a meal price calculator activity. This  activity is to write programs that 
obtain information from users that are computed for meaningful results.
'''

# To make a blank line space 
print()

#Accepting user information as decimal
child_meal_price = float(input("What is the price of a child's meal? "))
adult_meal_price = float(input("What is the price of an adult's meal? "))

#Accepting user information as whole numbers(integer)
number_of_children = int(input("How many children are there? "))
number_of_adults = int(input("How many adult are there? "))


#Program to determine the meal's subtotal using one line of code
subtotal = (child_meal_price * number_of_children) + (adult_meal_price * number_of_adults)

# \n is used to print blank line
print(f"\nSubtotal: ${subtotal:.2f}")
print()

# calculate Sale tax rate with the subtotal
tax_rate = float(input("What is the sales tax rate? "))
sales_tax = subtotal * (tax_rate / 100)
print(f"Sales Tax: ${sales_tax:.2f}")

#Sum of subtotal and sales tax to give total meal price 
total = subtotal + sales_tax
print(f"Total: ${total:.2f}")
print()

#Determine change by substracting payment from total  meal price
payment = float(input("What is the payment amount? "))
change = payment - total
print(f"Change: ${change:.2f}")
print()

                                                            # Creativity section

# Give meal discount of 2.5% when a customer purchases a total meal of $25 and above while displaying the discounted final change
discount_percent = 2.5
meal_discount =  total * (discount_percent / 100)
discount_customer_change = change + meal_discount

# This program calculates and display the extra purchase a customer needs to benefit from the 2.5% discount
extra_purchase_for_discount = 25 - total

# used \n for line break and the program below give the right response to customers about discount
qualified_discount = f"Discount: ${meal_discount:.2f} \nFinal change: ${discount_customer_change:.2f} "

no_discount = f"Dear customer, you are not qualify for a discount. \nYou need an extra purchase of ${extra_purchase_for_discount:.2f} to qualify."

discount = qualified_discount if total >= 25 else no_discount
print(discount)
print()
