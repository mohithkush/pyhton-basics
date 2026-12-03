# FizzBuzz: print 1 to 100, but "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for both.

for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)