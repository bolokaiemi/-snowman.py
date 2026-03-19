import random

def get_random_word():
    """
    Returns a random word from the list.

    >>> word = get_random_word()
    >>> isinstance(word, str)
    True
    """
    words = ["Snowman", "Winter", "Frost", "Git"]
    return random.choice(words)


def display_game_state(snowman_stages, wrong_guesses, display):
    """
    Displays the snowman and the word progress.

    >>> snow = ["stage0", "stage1"]
    >>> display_game_state(snow, 0, ["S", "_", "o", "w"])
    stage0
    Word: S _ o w
    """
    print(snowman_stages[wrong_guesses])
    print("Word:", " ".join(display))


def play_game():
    """
    Starts the snowman meltdown game.

    This function runs the interactive game loop.
    """
    word = get_random_word()
    display = ["_"] * len(word)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 4

    print("Welcome to Snowman Meltdown!")

    while "_" in display and wrong_guesses < max_wrong:

        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("Already guessed.")
            continue

        guessed_letters.append(guess)

        correct = False

        for i in range(len(word)):
            if word[i].lower() == guess:
                display[i] = word[i]
                correct = True

        if not correct:
            wrong_guesses += 1

    if "_" not in display:
        print("You win!")
    else:
        print("Game over!")