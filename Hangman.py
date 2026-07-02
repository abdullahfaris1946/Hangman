import random
hangman_stages = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']

words = ["good", "bad", "ugly"]
random_word = random.choice(words)
display = ["_"] * len(random_word)
print(" ".join(display))
lives = 6
guessed_letters = []
print(hangman_stages[0])
while "_" in display and lives > 0:
    guessed = input("Guess a letter: ").lower()
    if guessed in guessed_letters:
        print("You've already guessed that, try again.")
        print(f"You have {lives} left.")
        continue
    guessed_letters.append(guessed)
    if guessed not in random_word:
        lives -= 1
        print(hangman_stages[6 - lives])
    else:
        for position in range(len(random_word)):
            if random_word[position] == guessed:
                display[position] = guessed
    print(" ".join(display))
    print(f"You have {lives} left")
if lives ==0:
    print(f"You lose!\n")
    print(f"{hangman_stages[-1]}")
    print(f"The word was [{random_word}]")
else:
    print("""
    ***********
      You Win!
    ***********
          """)