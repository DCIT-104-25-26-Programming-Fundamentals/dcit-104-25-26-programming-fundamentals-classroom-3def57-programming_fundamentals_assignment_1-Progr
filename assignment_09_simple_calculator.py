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

def display_menu():
    """Prints the calculator menu to the console."""
    print("\n============================")
    print("     SIMPLE CALCULATOR")
    print("============================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")
    print("7. Quit")


def add(num1, num2):
    """Performs addition and returns the result."""
    return num1 + num2


def subtract(num1, num2):
    """Performs subtraction and returns the result."""
    return num1 - num2


def multiply(num1, num2):
    """Performs multiplication and returns the result."""
    return num1 * num2


def divide(num1, num2):
    """Performs division, handles zero division, and rounds to 2 decimal places."""
    if num2 == 0:
        return "Error: Cannot divide by zero."
    return round(num1 / num2, 2)


def modulus(num1, num2):
    """Performs modulus operation and handles division by zero."""
    if num2 == 0:
        return "Error: Cannot divide by zero."
    return num1 % num2


def exponentiate(num1, num2):
    """Performs exponentiation and returns the result."""
    return num1 ** num2


def get_numbers():
    """Helper function to safely collect two float inputs from the user."""
    try:
        num1 = float(input("Enter first number : "))
        num2 = float(input("Enter second number: "))
        return num1, num2
    except ValueError:
        print("Error: Invalid numeric input.")
        return None, None


def main():
    """Main application loop managing application flow."""
    while True:
        display_menu()
        choice = input("Select an operation (1-7): ").strip()
        print()  # Adds clean vertical space in console
        
        if choice == "7":
            print("Goodbye!")
            break
            
        if choice in ["1", "2", "3", "4", "5", "6"]:
            n1, n2 = get_numbers()
            if n1 is None or n2 is None:
                continue  # Skip to the next loop iteration if input was invalid
                
            if choice == "1":
                res = add(n1, n2)
                print(f"Result: {n1} + {n2} = {res}")
            elif choice == "2":
                res = subtract(n1, n2)
                print(f"Result: {n1} - {n2} = {res}")
            elif choice == "3":
                res = multiply(n1, n2)
                print(f"Result: {n1} * {n2} = {res}")
            elif choice == "4":
                res = divide(n1, n2)
                if isinstance(res, str):  # Checks if an error string was returned
                    print(res)
                else:
                    print(f"Result: {n1} / {n2} = {res}")
            elif choice == "5":
                res = modulus(n1, n2)
                if isinstance(res, str):
                    print(res)
                else:
                    print(f"Result: {n1} % {n2} = {res}")
            elif choice == "6":
                res = exponentiate(n1, n2)
                print(f"Result: {n1} ** {n2} = {res}")
        else:
            print("Invalid choice! Please enter a number between 1 and 7.")


# Run the application
if __name__ == "__main__":
    main()
