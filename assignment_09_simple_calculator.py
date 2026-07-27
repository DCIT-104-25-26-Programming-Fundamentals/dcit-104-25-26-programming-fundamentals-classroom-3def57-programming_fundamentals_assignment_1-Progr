# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 9
# =============================================================================
#
# TASK: Console-Based Simple Calculator
#
# Build a calculator program that runs in the console and performs basic
# arithmetic operations based on the user's input.
#
# -----------------------------------------------------------------------------
# OPERATIONS YOUR CALCULATOR MUST SUPPORT
# -----------------------------------------------------------------------------
#
#   1. Addition          ( + )    e.g.  10 + 3  =  13
#   2. Subtraction       ( - )    e.g.  10 - 3  =  7
#   3. Multiplication    ( * )    e.g.  10 * 3  =  30
#   4. Division          ( / )    e.g.  10 / 3  =  3.33
#   5. Modulus           ( % )    e.g.  10 % 3  =  1  (remainder)
#   6. Exponentiation    ( ** )   e.g.  2 ** 8  =  256
#   7. Quit
#
# -----------------------------------------------------------------------------
# HOW THE MENU SHOULD LOOK
# -----------------------------------------------------------------------------
#
#   ============================
#        SIMPLE CALCULATOR
#   ============================
#   1. Addition
#   2. Subtraction
#   3. Multiplication
#   4. Division
#   5. Modulus
#   6. Exponentiation
#   7. Quit
#   Select an operation (1-7):
#
# -----------------------------------------------------------------------------
# EXPECTED INTERACTION EXAMPLE
# -----------------------------------------------------------------------------
#
#   Select an operation (1-7): 4
#   Enter first number : 10
#   Enter second number: 3
#   Result: 10 / 3 = 3.33
#
#   Select an operation (1-7): 4
#   Enter first number : 5
#   Enter second number: 0
#   Error: Cannot divide by zero.
#
#   Select an operation (1-7): 7
#   Goodbye!
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - Each arithmetic operation MUST be written as its own function.
# - Use a loop so the calculator keeps running until the user selects Quit.
# - Division by zero must be caught and handled with a clear error message
#   (do NOT let the program crash).
# - Division results should be rounded to 2 decimal places.
# - Handle invalid menu choices gracefully.
#

#
# =============================================================================
# YOUR CODE BELOW — remove the # symbols from the scaffold and fill it in
# =============================================================================


def add(x, y):
    return x + y


def sub(x, y):
    return x - y


def mul(x, y):
    return x * y


def div(x, y):
    return None if y == 0 else x / y


def mod(x, y):
    return None if y == 0 else x % y


def power(x, y):
    return x ** y


def show_menu():
    print("=============================")
    print("     SIMPLE CALCULATOR")
    print("=============================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")
    print("7. Quit")


def get_inputs():
    try:
        x = float(input("Enter first number: "))
    except ValueError:
        print("Error: invalid number.")
        return None, None

    try:
        y = float(input("Enter second number: "))
    except ValueError:
        print("Error: invalid number.")
        return None, None

    return x, y


def main():
    while True:
        show_menu()
        opt = input("Select an operation (1-7): ").strip()

        if opt == "7":
            print("Goodbye!")
            break

        if opt not in {"1", "2", "3", "4", "5", "6"}:
            print("Invalid choice. Please enter a number from 1 to 7.")
            print()
            continue

        x, y = get_inputs()
        if x is None or y is None:
            print()
            continue

        if opt == "1":
            ans, op = add(x, y), "+"
        elif opt == "2":
            ans, op = sub(x, y), "-"
        elif opt == "3":
            ans, op = mul(x, y), "*"
        elif opt == "4":
            ans, op = div(x, y), "/"
            if ans is None:
                print("Error: Cannot divide by zero.")
                print()
                continue
            ans = round(ans, 2)
        elif opt == "5":
            ans, op = mod(x, y), "%"
            if ans is None:
                print("Error: Cannot divide by zero.")
                print()
                continue
        elif opt == "6":
            ans, op = power(x, y), "**"

        if opt != "4" and isinstance(ans, float) and ans.is_integer():
            ans = int(ans)

        print(f"Result: {x} {op} {y} = {ans}")
        print()


if __name__ == "__main__":
    main()

