import random

secret = random.randint(1, 5)
guess = int(input("Guess a number (1-5): "))

if guess == secret:
    print("Correct!")
else:
    print("Wrong! The number was", secret)
