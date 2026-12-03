# Convert temperature between Celsius and Fahrenheit.

temperature_scale = input("Enter the temperature scale you want to convert from (C for Celsius, F for Fahrenheit): ").upper()

if temperature_scale == "C":
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is equal to {fahrenheit}°F.")
elif temperature_scale == "F":
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"{fahrenheit}°F is equal to {celsius}°C.")
else:
    print("Invalid temperature scale. Please enter 'C' for Celsius or 'F' for Fahrenheit.")