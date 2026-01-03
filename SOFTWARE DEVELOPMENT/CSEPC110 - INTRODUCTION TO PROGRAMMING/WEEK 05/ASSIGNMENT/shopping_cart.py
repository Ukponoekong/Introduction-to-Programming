#Create extra item in the menu (6th item), item 5 now allows user to check discount and extra 
# purchase needed if they are not qualify for the discount. Handle errors that comes when a 
# customer enters wrong data type using "try except ValueError" if the user enter any character 
# rather than number.

"""
Author: Ukpono Ekong

W05 Project: Shopping Cart

Overview
Many apps use some type of shopping cart, where users can add items to the cart, remove 
items, view the contents of the cart, and see the total. Storing this collection of items 
requires keeping track of a list of items and updating it in various ways.

"""

shopping_items = []

item_prices = []

user_choice = ""

print("\nWelcome to the Shopping Cart Program!")

while user_choice != 6:

    print("\nPlease select one of the following: ")
    print("1. Add item")
    print("2. View cart")
    print("3. Remove item")
    print("4. Compute total")
    print("5. Check discount")
    print("6. Quit")

    try: #handle error when user enters a different character other than numbers
        user_choice = int(input("Please enter an action: "))
    except ValueError:    
        print("Invalid input! Enter a vaild number on the menu.")
        continue

    if user_choice not in[1, 2, 3, 4, 5, 6]:
        print("Invalid input! Choose your option from the menu.")
        
    if user_choice == 1:
        
        # item name can be any character of string and this wil not break my program
        response = input("What item would you like to add? ")

        try:  #handle error when user enters a different character other than numbers
            item_response = float(input(f"What is the price of '{response.lower()}'? "))
        except ValueError:
            print("Invalid input! Enter a vaild price on the menu.")
            continue
        
        shopping_items.append(response)
        item_prices.append(item_response) #add the price to the empty price list

        print(f"'{response.lower()}' has been added to the cart.")

    elif user_choice == 2:

        print("The contents of the shopping cart are:")
        for i in range(0, len(shopping_items)): 
            item = shopping_items[i]
            price = item_prices[i] #assigned the same index of the items to prices for human count positioning
            human_count = i + 1
            print(f"{human_count}. {item.capitalize()} - ${price:.2f}")

    elif user_choice == 3:

        print("The contents of the shopping cart are:")
        for i in range(0, len(shopping_items)):
            item = shopping_items[i]
            price = item_prices[i]
            human_count = i + 1
            print(f"{human_count}. {item.capitalize()} - ${price:.2f}")

        try:
            remove_item = int(input("\nWhich item do you want to remove? "))
        except ValueError:
            print("Invalid input! Enter a vaild number on the menu.")
            continue

        remove_item -= 1
        if remove_item not in(range(len(shopping_items))) and remove_item not in(range(len(shopping_items))):
            print("You made an invalid choice, choose your option from the menu.")
        else:
            shopping_items.pop(remove_item)
            item_prices.pop(remove_item)
            print("Item removed.")
        
    elif user_choice == 4:

        total_price = 0
        for i in range(0, len(item_prices)):
            price = item_prices[i]
            total_price += price
        print(f"The total price of the items in the shopping cart is ${total_price:.2f}")

    elif user_choice == 5:

        total_price = 0
        for i in range(0, len(item_prices)):
            price = item_prices[i]
            total_price += price
        
        #10% discount
        discount_rate = 10

        #discount amount limit
        discount_amount = 30

        #calculate discount from the total purchase
        discount = total_price * discount_rate / 100

        #Callculate new purchase balance for cutomers that are qualify for discount
        new_total = total_price -discount

        #calculate the amount needed to qualify for discount for customers that are not qualify
        extra_purchase = discount_amount - total_price

        if total_price >= discount_amount:
            print(f"Congratulations! Your discount is: ${discount:.2f}")
            print(f"You are to pay: ${new_total:.2f}")
        else:
            print(f"Dear customer, you need an extra purchase of ${extra_purchase:.2f} to qualify for the discount.")

    else:
        user_choice == 6
print("Thank you. Goodbye.")
print() 
