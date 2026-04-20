import random
import time

def play():
    print("Number Guessing Game")
    print("Guess a number between 1 and 100")

    secret = random.randint(1, 100)
    guesses = 0
    start = time.time()

    while True:
        try:
            user = int(input("Your guess: "))
            guesses += 1

            if user < secret:
                print("Too low")
            elif user > secret:
                print("Too high")
            else:
                end = time.time()
                print("Correct")
                print("Attempts:", guesses)
                print("Time:", round(end - start, 2), "seconds")
                break

        except ValueError:
            print("Enter a number only")

def main():
    while True:
        play()
        again = input("Play again? (y/n): ")
        if again != "y":
            break

main()
