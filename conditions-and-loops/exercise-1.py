# Check whether a integer number is even or odd, positive or negative.

number = int(input("Enter a integer: "))

if number > 0:
    if number % 2 == 0:
        print(f"{number} is a positive even number.")
    else:
        print(f"{number} is a positive odd number.")
elif number < 0:
    if number % 2 == 0:
        print(f"{number} is a negative even number.")
    else:
        print(f"{number} is a negative odd number.")
else:
    print("The number is zero, which is neither positive nor negative, and it is even.")