import random

def choose_difficulty():
    print("\nSelect Difficulty:")
    print("1. Easy (1-50)")
    print("2. Medium (1-100)")
    print("3. Hard (1-200)")

    while True:
        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            return 50
        elif choice == "2":
            return 100
        elif choice == "3":
            return 200
        else:
            print("Invalid choice! Select again.")


def play_game():
    print("\n===== NUMBER GUESSING GAME =====")

    maximum = choose_difficulty()
    secret_number = random.randint(1, maximum)
    attempts = 0

    print(f"\nGuess a number between 1 and {maximum}")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < 1 or guess > maximum:
                print(f"Enter a number between 1 and {maximum}!")
                attempts -= 1
                continue

            if guess < secret_number:
                print("Too low! Try a higher number.")

            elif guess > secret_number:
                print("Too high! Try a lower number.")

            else:
                print("\nCongratulations! You guessed it!")
                print("Total attempts:", attempts)
                return attempts

        except ValueError:
            print("Invalid input! Please enter a number.")


def main():
    best_score = None

    while True:
        attempts = play_game()

        if best_score is None or attempts < best_score:
            best_score = attempts
            print("New best score!")

        print("Best score:", best_score)

        replay = input("\nPlay again? (yes/no): ").lower()

        if replay != "yes":
            print("\nThanks for playing!")
            break


if __name__ == "__main__":
    main()