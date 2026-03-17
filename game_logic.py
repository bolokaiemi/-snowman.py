import random
from ascii_art import snowman

# :::::::::::::::::::::::::::::
# Get Random Word
# :::::::::::::::::::::::::::::
def get_random_word():
    words = ["Snowman", "Winter", "Frost", "Git"]
    return random.choice(words)


# :::::::::::::::::::::::::::::::
# Display Game State
# ::::::::::::::::::::::::::::::
def display_game_state(snowman_stages, wrong_guesses, display):
    print(snowman_stages[wrong_guesses])
    print("Word:", " ".join(display))


# ::::::::::::::::::::::::::::::
# Main Game Function
# ::::::::::::::::::::::::::::::
def play_game():

    word = get_random_word()

    display = ["_"] * len(word)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 4