# Write a program that takes a name and age and prints "Hello, X. You will be 100 in Y years.

name = input("Enter your name: ")
age = int(input("Enter your age: "))
years_until_100 = 100 - age
print(f"Hello {name}, You will be 100 in {years_until_100} years.")

