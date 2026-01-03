# Added a new story with other words to be filled in the story and a program that selects the right definite article for a noun in a sentence.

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