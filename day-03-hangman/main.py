import random

words = ["python", "github", "keyboard", "program", "function", "variable", "terminal"]

secret_word = random.choice(words)
guessed_letters = []
lives = 6

print("Welcome to Hangman!")

while lives > 0:
    # Build the display, e.g. "p _ t _ o _"
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print(f"\n{display}")

    # Check for a win
    if "_" not in display:
        print("You won! 🎉")
        break

    print(f"Lives left: {lives}")
    print(f"Guessed so far: {', '.join(guessed_letters)}")

    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that one.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Good guess!")
    else:
        lives -= 1
        print("Wrong!")

if lives == 0:
    print(f"\nYou lost. The word was '{secret_word}'.")