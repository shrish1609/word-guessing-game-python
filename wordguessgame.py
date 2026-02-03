import random
import zipfile
import pandas as pd

name = input("What is your name? ")
print("Good luck,", name)

# Load words
zip_path = "archive.zip"
with zipfile.ZipFile(zip_path) as z:
    txt_file = z.namelist()[0]
    words = z.read(txt_file).decode().split()

four_letter_words = [w.lower() for w in words if len(w) == 4 and w.isalpha()]

word = random.choice(four_letter_words)

turns = 7

print("\nGuess the word!")

while turns > 0:
    guess = input("Enter a 4-letter word: ").lower()

    if not guess.isalpha() or len(guess) != 4:
        print("Please enter a valid 4-letter word.")
        continue

    if guess == word:
        print("\n You Win!")
        print("The word is:", word)
        break

    feedback = []
    for i in range(4):
        if guess[i] == word[i]:
            feedback.append(guess[i])   
            # correct place   
        elif guess[i] in word:
            feedback.append("_")      
            # correct but wrong place 
        else:
            feedback.append("*")           
    print("Feedback:", " ".join(feedback))
            # not in word
    turns -= 1
    print("Wrong guess!")
    print("Turns left:", turns)

    if turns == 0:
        print("\n You Lose!")
        print("The word was:", word)
