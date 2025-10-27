import random
def guess_the_number():
    secret_number = random.randint(1, 100)
    print("Welcome to the number guessing game!")
    print("I have chosen a number between 1 and 100.")
    guess = 0  # Initialize guess to a value that won't match the secret number
    while guess != secret_number:
        try:
            guess = int(input("Enter your guess: "))
            if guess < secret_number:
                print("Too low! Try a higher number.")
            elif guess > secret_number:
                print("Too high! Try a lower number.")
            else:
                print(f"Congratulations! You guessed the correct number: {secret_number}!")
                break  # Exit the loop when the guess is correct.
        except ValueError:
            print("That's not a valid number. Please enter an integer.")
if __name__ == "__main__":
    guess_the_number()

