# game_logic.py

import random

def get_random_word(words_list):
    """Returns a random word from the provided list."""
    return random.choice(words_list)
    # Note: Cannot reliably doctest random output


def is_valid_guess(guess):
    """Checks if the guess is a single alphabetical character.

    >>> is_valid_guess("a")
    True
    >>> is_valid_guess("Z")
    True
    >>> is_valid_guess("ab")
    False
    >>> is_valid_guess("1")
    False
    >>> is_valid_guess("@")
    False
    >>> is_valid_guess("")
    False
    """
    return len(guess) == 1 and guess.isalpha()


def update_display(word, display, guess):
    """Updates the display list if the guess is correct.

    >>> update_display("Python", ["_", "_", "_", "_", "_", "_"], "p")
    ['P', '_', '_', '_', '_', '_']
    >>> update_display("Git", ["_", "_", "_"], "t")
    ['_', '_', 't']
    >>> update_display("Help", ["_", "_", "_", "_"], "x")
    ['_', '_', '_', '_']
    """
    guess = guess.lower()
    new_display = display.copy()
    for i in range(len(word)):
        if word[i].lower() == guess:
            new_display[i] = word[i]
    return new_display


def display_game_state(snowman, wrong_guesses, display, guessed_letters):
    """Prints the snowman, word progress, and guessed letters."""
    # Skipping doctest because output is multi-line and print-heavy
    print("\n" + "=" * 40)
    print(snowman[wrong_guesses])
    print("\nWord: ", " ".join(display))
    print("Guessed letters:", ", ".join(guessed_letters))
    print("=" * 40 + "\n")


if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)