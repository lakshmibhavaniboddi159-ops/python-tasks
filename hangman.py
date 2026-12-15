import random

words = ["apple", "mango", "tiger", "chair", "train"]

secret_word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("Welcome to Hangman Game!")
print("Guess the word one letter at a time. You have 6 wrong attempts.")

while wrong_guesses < max_wrong:
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display.strip())
    print("Wrong attempts left:", max_wrong - wrong_guesses)

    if "_" not in display:
        print("Congratulations! You guessed the word:", secret_word)
        break

    guess = input("Enter a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid alphabet letter (A-Z).")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter. Try another one.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Good guess! The letter is in the word.")
    else:
        wrong_guesses += 1
        print("Wrong guess! The letter is not in the word.")

if wrong_guesses == max_wrong:
    print("\nGame Over! The word was:", secret_word)