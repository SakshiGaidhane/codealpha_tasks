import random

# Step 1: List of words
words = ["apple", "banana", "grape", "mango", "peach"]

# Step 2: Randomly choose a word
word = random.choice(words)

# Step 3: Create a display with underscores
guessed_word = ["_"] * len(word)

# Step 4: Initialize variables
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("🎯 Welcome to Hangman Game!")

# Step 5: Game loop
while wrong_guesses < max_wrong and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Wrong guesses left:", max_wrong - wrong_guesses)
    print("Guessed letters:", guessed_letters)

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠️ You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("✅ Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("❌ Wrong guess!")
        wrong_guesses += 1

# Step 6: Result
if "_" not in guessed_word:
    print("\n🎉 Congratulations! You guessed the word:", word)
else:
    print("\n😢 Game Over! The word was:", word)