##Hang Man
import random

def choose_word():
    words = ["guru", "tarun", "siva", "sridhar"]
    return random.choice(words)

def display_word(word, guessed_letters):
    result = ""
    for letter in word:
        if letter in guessed_letters:
            result += letter + " "
        else:
            result += "_ "
    return result

def hangman():
    word = choose_word()
    guessed_letters = []
    attempts = 6

    print("Welcome to Hangman Game!")

    while attempts > 0:
        print("\nWord:", display_word(word, guessed_letters))
        guess = input("Enter a letter: ").lower()

        if guess in guessed_letters:
            print("Already guessed!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct!")
        else:
            attempts -= 1
            print("Wrong! Attempts left:", attempts)

        if all(letter in guessed_letters for letter in word):
            print("\nYou won! The word is:", word)
            return

    print("\nGame Over! The word was:", word)

hangman()