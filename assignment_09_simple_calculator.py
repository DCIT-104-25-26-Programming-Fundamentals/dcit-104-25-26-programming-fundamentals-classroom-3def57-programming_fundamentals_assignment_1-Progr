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
def add(a, b):
    """
    Add two numbers.
    

    
    Args:
        a: First number
        b: Second number
        
    Returns:
        The sum of a and b
    """
    return a + b


def subtract(a, b):
    """
    Subtract two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        The difference of a and b
    """
    return a - b


def multiply(a, b):
    """
    Multiply two numbers.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        The product of a and b
    """
    return a * b


def divide(a, b):
    """
    Divide two numbers.
    
    Args:
        a: First number (dividend)
        b: Second number (divisor)
        
    Returns:
        The quotient of a and b rounded to 2 decimal places,
        or None if division by zero is attempted
    """
    if b == 0:
        print("Error: Cannot divide by zero.")
        return None
    
    return round(a / b, 2)




def modulus(a, b):
    """
    Calculate the remainder of division.
    
    Args:
        a: First number
        b: Second number
        
    Returns:
        The remainder of a divided by b,
        or None if b is zero
    """
    if b == 0:
        print("Error: Cannot calculate modulus with zero.")
        return None
    
    return a % b


def exponentiate(a, b):
    """
    Raise a number to a power.
    
    Args:
        a: Base number
        b: Exponent
        
    Returns:
        a raised to the power of b
    """
    return a ** b


def get_numbers():
    """
    Get two numbers from the user.
    
    Returns:
        A tuple of (num1, num2) if both are valid floats,
        or (None, None) if there's an error
    """
    try:
        num1 = float(input("Enter first number : "))
        num2 = float(input("Enter second number: "))
        return num1, num2
    
    except ValueError:
        print("Error: Please enter valid numbers.")
        return None, None


def display_menu():
    """
    Display the calculator menu and return the user's choice.
    
    Returns:
        The user's choice as a string
    """
    print("\n" + "="*28)
    print("     SIMPLE CALCULATOR")
    print("="*28)
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")
    print("7. Quit")
    print("="*28)
    
    choice = input("Select an operation (1-7): ").strip()
    return choice


# Main block
if __name__ == "__main__":
    while True:
        choice = display_menu()
        
        if choice == '1':
            # Addition
            num1, num2 = get_numbers()
            if num1 is not None and num2 is not None:
                result = add(num1, num2)
                print(f"Result: {num1} + {num2} = {result}")
        
        elif choice == '2':
            # Subtraction
            num1, num2 = get_numbers()
            if num1 is not None and num2 is not None:
                result = subtract(num1, num2)
                print(f"Result: {num1} - {num2} = {result}")
        
        elif choice == '3':
            # Multiplication
            num1, num2 = get_numbers()
            if num1 is not None and num2 is not None:
                result = multiply(num1, num2)
                print(f"Result: {num1} * {num2} = {result}")
        
        elif choice == '4':
            # Division
            num1, num2 = get_numbers()
            if num1 is not None and num2 is not None:
                result = divide(num1, num2)
                if result is not None:
                    print(f"Result: {num1} / {num2} = {result}")
        
        elif choice == '5':
            # Modulus
            num1, num2 = get_numbers()
            if num1 is not None and num2 is not None:
                result = modulus(num1, num2)
                if result is not None:
                    print(f"Result: {num1} % {num2} = {result}")
        
        elif choice == '6':
            # Exponentiation
            num1, num2 = get_numbers()
            if num1 is not None and num2 is not None:
                result = exponentiate(num1, num2)
                print(f"Result: {num1} ** {num2} = {result}")
        
        elif choice == '7':
            # Quit
            print("Goodbye!")
            break
        
        else:
            print("Error: Invalid choice. Please enter 1, 2, 3, 4, 5, 6, or 7.")
# =============================================================================

