# Name: Shashank Sahu
# Unit: 2
# Question: 2.3
# Topic: Scientific Calculator & Exception Handling

import math
class NegativeSqrtError(Exception):
    pass
history = []



def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b


def power(a, b):
    return math.pow(a, b)


def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Negative number not allowed")
    return math.sqrt(a)


def logarithm(a):
    return math.log(a)


def sine(a):
    return math.sin(math.radians(a))


def cosine(a):
    return math.cos(math.radians(a))


def tangent(a):
    return math.tan(math.radians(a))


# Main Calculator Menu
while True:

    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. Show History")
    print("12. Exit")

    try:

        choice = int(input("Enter your choice: "))

        if choice == 12:
            print("Calculator Closed!")
            break

        if choice == 11:
            print("\nCalculation History:")
            for item in history:
                print(item)
            continue

        if choice < 1 or choice > 12:
            raise ValueError("Invalid choice")

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = add(a, b)

            elif choice == 2:
                result = subtract(a, b)

            elif choice == 3:
                result = multiply(a, b)

            elif choice == 4:
                result = divide(a, b)

            else:
                result = power(a, b)

        else:
            a = float(input("Enter number: "))

            if choice == 6:
                result = square_root(a)

            elif choice == 7:
                result = logarithm(a)

            elif choice == 8:
                result = sine(a)

            elif choice == 9:
                result = cosine(a)

            elif choice == 10:
                result = tangent(a)

        print("Result:", result)

        history.append(result)

    except ValueError as e:
        print("Value Error:", e)

    except ZeroDivisionError as e:
        print("Division Error:", e)

    except OverflowError:
        print("Number is too large!")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    except Exception as e:
        print("Error:", e)

    else:
        print("Calculation completed successfully!")

    finally:
        print("Calculator operation finished.")


print("\nFinal Calculation History:")
print(history)