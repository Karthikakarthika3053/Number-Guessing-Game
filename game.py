import random


def play_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 5

    print("=== Welcome to the Number Guessing Game! ===")
    print(f"I am thinking of a number between 1 and 100. You have {max_attempts} attempts.")

    while attempts < max_attempts:
        try:
            guess = int(input(f"\nAttempt {attempts + 1}/{max_attempts} - Enter your guess: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Congratulations! You guessed {secret_number} in {attempts} attempts!")
            return

    print(f"\nGame over! The secret number was {secret_number}.")


if __name__ == "__main__":
    play_game()
