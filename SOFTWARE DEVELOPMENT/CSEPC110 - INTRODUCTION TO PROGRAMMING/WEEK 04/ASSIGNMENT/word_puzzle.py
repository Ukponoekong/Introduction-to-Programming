#Create a different word puzzle game to show creativity by making player to have limited guesses (5 times). Also use while loop to ask 
# players if they would want to play again, if they say yes, the game starts again and if no, the game will end.

"""
W04 Project: Word Puzzle

Author: Ukpono Ekong

This is an interactive word puzzle game that allows the user to make guesses 
until they get the answer correct, and hints are provided along the way.
"""

print("\nWelcome to the word guessing game!")

secret_words = "found"

guess = ""

guess_count = 0

hint = ' '

for i in secret_words: #loop through each letter of the secret word

    hint += '_ ' # represent each secret word with underscore to show hint to users

print(f"\nYour hint is: {hint}")


while guess != secret_words: #keep prompting the user for secret word as far as the quess is not up to secret word. 
    
    same_length = False 
   
    while(not same_length):
        
        guess = input("\nWhat is your guess? ").lower()
        guess_count += 1
          
        if len(guess) != len(secret_words):
            print("\nSorry, the guess must have the same number of letters as the secret word.")
        else:
            same_length = True
            
            
    if guess == secret_words:
        break
        
    hint = ' '
    for i, a in enumerate(guess): #loop through the position and the letter of the guess word
        letter = '_ '

        for j, b in enumerate(secret_words): #loop through the position and the letter of the secret word

            if(a == b and i == j): # compare the position and letter of the guess word and the secret word to see if they matches
                letter = a.capitalize() + ' '  # If they matches, replace with Capital letter(s) as hint
            elif (a == b):
                letter = a.lower() + ' '

        hint = hint + letter
    
    print(f"\nYour hint is: {hint}")

print(f"\nCongratulations! You guessed it! \n\nIt took you {guess_count} guesses.")

print()


#creativity section

Play_again = input("\nWould you like to play a bonus round, you will have 5 chances to guess (yes/no)? ").lower()

play_again = "yes"
    
while play_again == "yes":
    if Play_again != "yes":
        break

    hidden_word = "steve"

    word_guess = " "

    count = 0

    guess_limit = 5
    
    while word_guess != hidden_word and count < guess_limit:
        word_guess = input("\nWhat is your guess? ").lower()
        count  += 1

        if len(word_guess) != len(hidden_word):
            print("\nYour guess word must be the same with the hidden word.")

        if count == guess_limit and len(word_guess) != len(hidden_word):
            print("And you have also exhausted your number of guesses.")
            break
        elif count == guess_limit:
            print("\nYou have exhausted your number of guesses.")
            break # once the player exhaust the number of guess, break this bock of code

        elif word_guess == hidden_word:
            print(f"\nCongratulations! It took you {count} guesses.")
        
    play_again = input("\nWould you like to play again (yes/no)? ").lower()
print("\nThank you for playing, good bye.")
print()


