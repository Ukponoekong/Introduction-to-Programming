

#creativity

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
            print("\nYour guess word must be the same with the hidden word")

        if count == guess_limit and len(word_guess) != len(hidden_word):
            print("\nYour guess trial has finished")
            break
        elif count == guess_limit:
            print("\nYou have exhausted your number of guesses.")
            break # once the player exhaust the number of guess, break this bock of code

        elif word_guess == hidden_word:
            print(f"\nCongratulations! It took you {count} guesses.")
        
    play_again = input("\nWould you like to play again (yes/no)? ").lower()
print("\nThank you for playing, good bye.")
print()
