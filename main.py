import random

WORDS = ["python", "apple", "computer", "india", "college"]

def main():
    secret_word = random.choice(WORDS)
    guessed_letters = []
    guesses_left = 8

    while guesses_left > 0:
        display = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display += letter.upper()
            else:
                display += "-"

        print("\nThe word now looks like this:", display)

        if "-" not in display:
            print("Congratulations! You guessed the word!")
            return

        print("You have", guesses_left, "guesses left")

        guess = input("Type a letter: ").lower()

        if guess in secret_word:
            print("That guess is correct.")
            guessed_letters.append(guess)
        else:
            print("There are no", guess, "'s in the word.")
            guesses_left -= 1

    print("Sorry, you lost.")
    print("The word was:", secret_word)

main()