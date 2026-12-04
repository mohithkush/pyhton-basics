# Print the Fibonacci series up to n terms.

terms = int(input("Enter the number of terms: "))

if terms <= 0:
    print("Invalid input. Please enter a positive integer.")
elif terms == 1:
    print("Fibonacci series up to", terms, "term")
    print(0)
else:
    print("Fibonacci series up to", terms, "terms")
    a, b = 0, 1
    for _ in range(terms):
        print(a)
        a, b = b, a + b
