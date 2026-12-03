# Print the multiplication table of any integernumber.

number = int(input("Enter an integer number: "))
print(f"Multiplication table of {number}:")
for i in range(1, 11):
    result = i * number
    print(f"{number} x {i} = {result}")