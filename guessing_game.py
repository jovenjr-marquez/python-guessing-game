import random

def main():
    secret_number = random.randint(1, 20)
    attempts = 0

    print("I'm thinking of a number from 1 to 20.")

    while True:
        guess_text = input("Your guess (or q to quit): ").strip()

        if guess_text.lower() == "q":
            print(f"The number was {secret_number}. Thanks for playing!")
            break

        if not guess_text.isdigit():
            print("Please enter a whole number from 1 to 20.")
            continue

        guess = int(guess_text)

        if not 1 <= guess <= 20:
            print("Your guess must be between 1 and 20.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low. Try again!")
        elif guess > secret_number:
            print("Too high. Try again!")
        else:
            print(f"You got it in {attempts} guess(es)!")
            break

if __name__ == "__main__":
    main()
