import random

# Predefined list of 5 words
words = ["python", "computer", "programming", "developer", "database"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of incorrect guesses allowed
max_attempts = 6
wrong_guesses = 0

print("================================")
print("       HANGMAN GAME")
print("================================")
print("Guess the word one letter at a time!")
print(f"You have {max_attempts} incorrect guesses.\n")

# Create hidden version of the word
display_word = ["_"] * len(word)

while wrong_guesses < max_attempts and "_" in display_word:

    print("Word:", " ".join(display_word))
    print("Guessed letters:", " ".join(guessed_letters))
    print(f"Incorrect guesses left: {max_attempts - wrong_guesses}")

    guess = input("Enter a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.\n")
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter!\n")
        continue

    guessed_letters.append(guess)

    # Check whether the guess is in the word
    if guess in word:
        print("Correct guess! 🎉\n")

        # Reveal the guessed letter
        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess

    else:
        wrong_guesses += 1
        print("Wrong guess! ❌\n")

# Game result
if "_" not in display_word:
    print("================================")
    print("🎉 Congratulations! You won!")
    print("The word was:", word)
    print("================================")
else:
    print("================================")
    print("💀 Game Over!")
    print("The word was:", word)
    print("================================")