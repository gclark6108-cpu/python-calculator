"""
Python Calculator

A simple beginner-friendly calculator project.

Author: GEANNA CLARK
Version: 1.0
"""


def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y


def divide(x, y):
    if y == 0:
        return "Cannot divide by zero!"
    return x / y


print("=" * 35)
print("       PYTHON CALCULATOR")
print("=" * 35)
print("Author: GEANNA CLARK")
print("Version: 1.0")
print()


while True:

    print("\nSelect Operation")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")

    choice = input("\nEnter choice (1-5): ")

    if choice == "5":
        print("\nThank you for using Calculator!")
        break

    if choice in ("1", "2", "3", "4"):

        try:
            number1 = float(input("Enter first number: "))
            number2 = float(input("Enter second number: "))

            if choice == "1":
                result = add(number1, number2)
                symbol = "+"

            elif choice == "2":
                result = subtract(number1, number2)
                symbol = "-"

            elif choice == "3":
                result = multiply(number1, number2)
                symbol = "*"

            elif choice == "4":
                result = divide(number1, number2)
                symbol = "/"

            print("-" * 35)
            print(f"{number1} {symbol} {number2} = {result}")
            print("-" * 35)

        except ValueError:
            print("Please enter numbers only.")

    else:
        print("Invalid choice!")