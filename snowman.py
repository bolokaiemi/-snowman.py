"""
Snowman Meltdown Game

A simple letter-guessing game where the player tries to reveal a secret word.
Each incorrect guess causes the ASCII snowman to melt step by step.

The player wins if they reveal the full word before the snowman completely melts.
"""

import random
from ascii_art import snowman
from game_logic import get_random_word, display_game_state


def play_game():
    words = ["python", "git", "github", "snowman", "meltdown", "help"]
    word = random.choice(words).capitalize()

    display = ["_"] * len(word)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = len(snowman) - 1  # dynamic based on stages

    print("\n☃️ Welcome to Snowman Meltdown! ☃️\n")

    while "_" in display and wrong_guesses < max_wrong:

        # Clearer display
        display_game_state(snowman, wrong_guesses, display, guessed_letters)

        guess = input("Guess ONE letter: ").strip()

        # ✅ Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a SINGLE alphabetical letter.\n")
            continue

        guess_lower = guess.lower()

        # Prevent repeated guesses
        if guess_lower in guessed_letters:
            print("⚠️ You already guessed that letter.\n")
            continue

        guessed_letters.append(guess_lower)

        correct_guess = False

        for i in range(len(word)):
            if word[i].lower() == guess_lower:
                display[i] = word[i]
                correct_guess = True

        if not correct_guess:
            wrong_guesses += 1
            print("🔥 Wrong guess! The snowman melts...\n")

    # Final result
    display_game_state(snowman, wrong_guesses, display, guessed_letters)

    if "_" not in display:
        print("🎉 Congratulations, you saved the snowman! ⛄")
    else:
        print(f"💀 Game Over! The word was: {word}")


# ✅ Replay loop
while True:
    play_game()

    replay = input("\nDo you want to play again? (y/n): ").strip().lower()
    if replay != "y":
        print("Thanks for playing! 👋")
        break