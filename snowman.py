

import random

# Words written in proper format
words = ["Snowman", "Winter", "Frost", "Git"]
word = random.choice(words)

# Ensure proper capitalization (extra safety)
word = word.capitalize()

display = ["_"] * len(word)
guessed_letters = []
wrong_guesses = 0
max_wrong = 4

snowman = [
"""
      ___
     /___\\
     (o o)
     ( : )
     ( : )
""",
"""
      ___
     /___\\
     (o o)
     ( : )
""",
"""
      ___
     /___\\
     (o o)
""",
"""
      ___
     /___\\
""",
"""
      (melting...)
"""
]

print("Welcome to Snowman Meltdown!\n")

while "_" in display and wrong_guesses < max_wrong:

    print(snowman[wrong_guesses])
    print("Word:", " ".join(display))

    guess = input("\nGuess ONE letter: ")

    if len(guess) != 1:
        print("Please enter only ONE letter!\n")
        continue

    guess_lower = guess.lower()

    if guess_lower in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess_lower)

    if guess_lower in word.lower():
        for i, letter in enumerate(word):
            if letter.lower() == guess_lower:
                display[i] = letter
    else:
        wrong_guesses += 1
        print("Wrong guess! The snowman melts...\n")

# Result
if "_" not in display:
    print("\nWord:", " ".join(display))
    print("Congratulations, you saved the snowman! ⛄")
else:
    print(snowman[wrong_guesses])
    print(f"Game Over! The word was: {word}")