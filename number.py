import random

# 1. The computer selects a random number between 1 and 20
secret_number = random.randint(1, 20)
print("I am thinking of a number between 1 and 20.")

# 2. Start a loop to keep the game running until the player guesses correctly
while True:
    # Get user input and convert it from text to a number
    guess = int(input("Take a guess: "))

    # 3. Check the user's guess against the secret number
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Correct! You guessed my number!")
        break  # Exit the loop and end the game
