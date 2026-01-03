import random

keep_playing = "yes"

while keep_playing == "yes":
    random_number = random.randint(1, 100)
    guess_count = 0
    guess = -1
    while guess != random_number:
        guess = int(input("\nWhat is your guess? "))
        guess_count = guess_count + 1

        if guess < random_number:
            print("\nHigher")
        elif guess > random_number:
            print("\nLower")
        else:
            print("\nYou guess it!")
    print(f"\nIt took you {guess_count} guesses.")

    keep_playing = input("\nWould you like to play again (yes/no) ?")
print("\nThank you for playing, good bye.")