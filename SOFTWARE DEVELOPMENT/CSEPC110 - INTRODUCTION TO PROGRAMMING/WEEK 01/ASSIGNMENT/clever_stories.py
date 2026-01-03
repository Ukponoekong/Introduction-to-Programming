# Added a new story with other prompt words to be filled in the story. A program that selects the right definite article for a noun in a sentence.

"""
W01 Project: Clever Stories

This is a Mad Libs funny story activity. Users are asked 
with prompt for words without context and these words are 
fixed in pre-determined format that may result in funny statements.
"""
# \n is used to make a blank line to provide accurate formating
print(" \nPlease enter the following:")

#This print a blank line space
print()

adjective_word = input("adjective: ") 
animal = input("animal: ")
first_verb = input("verb: ")
exclamation_word = input("exclamation: ")
second_verb = input("verb: ")
third_verb = input("verb: ")

print()
print("Your story is:")
print()

print("The other day, I was really in trouble. It all started when I saw a very")
print(f'{adjective_word.lower()} {animal.lower()} {first_verb.lower()} down the hallway. "{exclamation_word.capitalize()}!" I yelled. But all')
print(f"I could think to do was to {second_verb.lower()} over and over. Miraculously,")
print(f"that caused it to stop, but not before it tried to {third_verb.lower()}")
print("right in front of my family.")
print()


# Creativity section

# \n is used to print blank line space
plural_noun = input("\nPlural noun: ")
verb_one = input("Verb: ")
adjective = input("Adjective: ")
exclamation = input("Exclamation: ")
noun_one = input("Noun: ")
noun_two = input("Noun: ")
verb_two = input("Verb: ")

# This program is to assign the correct definite article to a noun 
article_for_noun_one= "an" if noun_one[0].lower() in "aeiou" else "a "
article_for_noun_two = "an" if noun_two[0].lower() in "aeiou" else "a"

# print blank line space
print()
print("Your story is:")
print()

print(f"Learning Python can be an amazing journey with all these {plural_noun.lower()} to remember.")
print(f"I tried to {verb_one.lower()} a {adjective.lower()} variable yesterday.")
print(f'"{exclamation.capitalize()}!" I shouted when I saw the error at first.')
print(f"It needed {article_for_noun_one} {noun_one.lower()} but I used {article_for_noun_two} {noun_two.lower()} instead.")
print(f"Now I must {verb_two.lower()} and try again as quitting is not an option.")
print()  