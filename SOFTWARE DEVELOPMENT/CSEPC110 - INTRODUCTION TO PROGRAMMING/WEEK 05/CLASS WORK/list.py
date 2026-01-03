
# create a sample of list with items
print()
my_friends = ["basey, peter, ekong, umoh, justice"]
for friend in my_friends:
    print(friend.title())
print()
# create an empty list and add items to it with the correct method
fruits = []

fruits.append("apple")
fruits.append("orange")
fruits.append("bannana")

print(fruits)
print()
for fruit in fruits:
    print(fruit) # loop through and print each items

# create an empty list and add users items it
groceries = []
groceries.append("Bama")
groceries.append("Biscuit")
new_grocery = input("\nWhat are your gorcery? ")
groceries.append(new_grocery)
print()
print(groceries)
for grocery in groceries:
    print(grocery)
print()

# Using while loop and for loop with list

clients = []

new_clients = ""

while new_clients != "quit":
    new_clients = input("\nWhat is the new client name? ")
    if new_clients != "quit":
        clients.append(new_clients)

print(f"\nThe new clients are:")
for client in clients:
    print(f"{client}")


groceries = list()

groceries.append("bread, Milk, Sugar, Bama")
for grocery in groceries:
    print(grocery)


#Practice creating lists, adding to them, and iterating through them.
print()
friends = []

friends_names = ""

while friends_names != "end":
    friends_names = input("\nWhat are the name of your friends? ").lower()
    if friends_names != "end":
        friends.append(friends_names.title())
print("\nYour friends names are:")

for friend in friends:
    print(f"{friend}")
print()