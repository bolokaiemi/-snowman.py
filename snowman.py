import random
from ascii_art import snowman

"""
Snowman Meltdown Game

A simple letter-guessing game where the player tries to reveal a secret word.
Each incorrect guess causes the ASCII snowman to melt step by step.

The player wins if they reveal the full word before the snowman completely melts.
"""


from game_logic import get_random_word, display_game_state, play_game


# Words written in proper format
words = ["python", "git", "github", "snowman", "meltdown", "help"]
word = random.choice(words)

# Ensure proper capitalization (extra safety)
word = word.capitalize()

display = ["_"] * len(word)
guessed_letters = []
wrong_guesses = 0
max_wrong = 4


print("Welcome to Snowman Meltdown!\n")

while "_" in display and wrong_guesses < max_wrong:

    # Show the current snowman stage
    print(snowman[wrong_guesses])

    # Display the word progress
    print("Word:", " ".join(display))

    guess = input("\nGuess ONE letter: ")

    # Only allow one character
    if len(guess) != 1:
        print("Please enter only ONE letter.\n")
        continue

    guess_lower = guess.lower()

    # Prevent repeated guesses
    if guess_lower in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess_lower)

    correct_guess = False

    # Check the word letter by letter
    for i in range(len(word)):
        if word[i].lower() == guess_lower:
            display[i] = word[i]  # keeps original case
            correct_guess = True

    # Handle incorrect guesses
    if not correct_guess:
        wrong_guesses += 1
        print("Wrong guess! The snowman melts...\n")


# Game result
if "_" not in display:
    print("\nWord:", " ".join(display))
    print("Congratulations, you saved the snowman! ⛄")
else:
    print(snowman[wrong_guesses])
    print(f"Game Over! The word was: {word}")