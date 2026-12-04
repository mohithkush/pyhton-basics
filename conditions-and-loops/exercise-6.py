# Number guessing game with hints ("too high", "too low").

number_to_guess = 42  # You can change this number to any integer you want
guess = int(input("Guess the number: "))

while guess != number_to_guess:
    if guess < number_to_guess:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")
    guess = int(input("Guess the number: "))

print("Congratulations! You've guessed the correct number:", number_to_guess)