# Day 1 - Python fundamentals practice
# Date: 24 December 2026

# Sum of two numbers
first = int(input("Enter first number: "))
second = int(input("Enter second number: "))
print(f"Sum: {first + second}")

# Mini calculator
a = float(input("Enter first value: "))
operator = input("Choose an operator (+, -, *, /): ")
b = float(input("Enter second value: "))

if operator == "+":
    print(f"Result: {a + b}")
elif operator == "-":
    print(f"Result: {a - b}")
elif operator == "*":
    print(f"Result: {a * b}")
elif operator == "/":
    if b != 0:
        print(f"Result: {a / b}")
    else:
        print("Cannot divide by zero.")
else:
    print("Invalid operator.")

# Bill calculation
price = float(input("Enter price per item: "))
quantity = int(input("Enter quantity: "))
print(f"Total bill: ₹{price * quantity:.2f}")

# Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9 / 5) + 32
print(f"Temperature in Fahrenheit: {fahrenheit:.2f}")

# Approximate age from birth year
birth_year = int(input("Enter your birth year: "))
print(f"Your approximate age: {2026 - birth_year}")

# Even or odd
number = int(input("Enter an integer: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
