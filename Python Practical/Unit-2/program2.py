# Unit 2 - Question 2.3
# Scientific Calculator with Exception Handling

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    try:
        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Exit")

        choice = int(input("Enter choice: "))

        if choice == 9:
            break

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = a + b
            elif choice == 2:
                result = a - b
            elif choice == 3:
                result = a * b
            elif choice == 4:
                result = a / b
            else:
                result = a ** b

        elif choice == 6:
            a = float(input("Enter number: "))
            if a < 0:
                raise NegativeSqrtError("Negative square root!")
            result = math.sqrt(a)

        elif choice == 7:
            a = float(input("Enter number: "))
            result = math.log(a)

        elif choice == 8:
            a = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(a))

        else:
            print("Invalid choice")
            continue

        print("Result:", result)
        history.append(result)

    except ValueError:
        print("Invalid input!")

    except ZeroDivisionError:
        print("Cannot divide by zero!")

    except OverflowError:
        print("Number too large!")

    except NegativeSqrtError as e:
        print(e)

    except (ValueError, OverflowError) as e:
        print("Calculation error:", e)

    except Exception as e:
        print("Error:", e)

    else:
        print("Calculation successful!")

    finally:
        print("Audit: Calculator operation completed.")

print("\nCalculation History:", history)
