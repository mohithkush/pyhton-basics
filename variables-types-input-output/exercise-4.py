# Swap two integers without using a third one.

integer1 = int(input("Enter the first integer: "))
integer2 = int(input("Enter the second integer: "))

print(f"Before swapping: first integer = {integer1}, second integer = {integer2}")

integer1 = integer1 + integer2
integer2 = integer1 - integer2
integer1 = integer1 - integer2

print(f"After swapping: first integer = {integer1}, second integer = {integer2}")