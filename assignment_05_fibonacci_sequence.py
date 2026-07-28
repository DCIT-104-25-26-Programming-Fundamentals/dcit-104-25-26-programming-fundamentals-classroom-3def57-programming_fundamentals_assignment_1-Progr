# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 5
# Topic: Loops, Sequences, and Functions
# =============================================================================
#
# TASK: Fibonacci Sequence Generator
#
# The Fibonacci sequence is a series of numbers where each number is the sum
# of the two numbers before it:
#
#   0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
#
# Write a Python program with TWO parts, each implemented as a function.
#
# -----------------------------------------------------------------------------
# PART A — Print the First N Terms
# -----------------------------------------------------------------------------
# - Ask the user how many terms (N) to display.
# - Print the first N numbers of the Fibonacci sequence on one line.
#
# Example:
#   How many terms? 7
#   Fibonacci sequence: 0 1 1 2 3 5 8
#
# -----------------------------------------------------------------------------
# PART B — Check if a Number Belongs to the Sequence
# -----------------------------------------------------------------------------
# - Ask the user to enter a number.
# - Determine whether that number is a Fibonacci number.
# - Print an appropriate message.
#
# Example:
#   Enter a number to check: 13
#   13 is a Fibonacci number.
#
#   Enter a number to check: 20
#   20 is NOT a Fibonacci number.
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - Use a loop (not recursion) to generate the sequence in both parts.
# - N must be a positive integer. If it is not, print an error message.
# - Each part must be implemented in its own function (see scaffold below).
#

#
# =============================================================================
def print_fibonacci_sequence(n):
    """
    Print the first N terms of the Fibonacci sequence.
    
    Args:
        n: The number of terms to display
        
    Returns:
        True if successful, False if invalid input
    """
    # Validate that n is a positive integer
    if n <= 0:
        print("Error: Please enter a positive integer.")
        return False


    
    # Generate the first n Fibonacci numbers
    sequence = []
    
    if n >= 1:
        sequence.append(0)
    if n >= 2:
        sequence.append(1)
    
    # Generate remaining terms using a loop
    for i in range(2, n):
        next_term = sequence[i - 1] + sequence[i - 2]
        sequence.append(next_term)
    
    # Display the sequence
    print("Fibonacci sequence:", " ".join(map(str, sequence)))
    return True


def is_fibonacci_number(num):
    """
    Check if a number belongs to the Fibonacci sequence.
    
    Args:
        num: The number to check
        
    Returns:
        True if num is a Fibonacci number, False otherwise
    """
    # Handle negative numbers
    if num < 0:
        return False
    
    # Generate Fibonacci numbers until we reach or exceed num
    fib_prev = 0
    fib_curr = 1
    
    # Check if num is 0 or 1
    if num == 0 or num == 1:
        return True
    
    # Generate Fibonacci sequence using a loop
    while fib_curr < num:
        fib_next = fib_prev + fib_curr
        fib_prev = fib_curr
        fib_curr = fib_next
    
    # Check if we found the number
    return fib_curr == num


def check_fibonacci_number(num):
    """
    Check if a number is in the Fibonacci sequence and print the result.
    
    Args:
        num: The number to check
    """
    if is_fibonacci_number(num):
        print(f"{num} is a Fibonacci number.")
    else:
        print(f"{num} is NOT a Fibonacci number.")


# Main block
if __name__ == "__main__":
    while True:
        print("\n" + "="*50)
        print("FIBONACCI SEQUENCE GENERATOR")
        print("="*50)
        print("1. Print the first N terms")
        print("2. Check if a number is a Fibonacci number")
        print("3. Exit")
        print("="*50)
        
        choice = input("Choose an operation (1-3): ").strip()
        
        if choice == '1':
            # Part A: Print first N terms
            print("\n--- PRINT FIRST N TERMS ---")
            try:
                n = int(input("How many terms? "))
                print_fibonacci_sequence(n)
            except ValueError:
                print("Error: Please enter a valid integer.")
        
        elif choice == '2':
            # Part B: Check if number is Fibonacci
            print("\n--- CHECK IF NUMBER IS FIBONACCI ---")
            try:
                num = int(input("Enter a number to check: "))
                check_fibonacci_number(num)
            except ValueError:
                print("Error: Please enter a valid integer.")
        
        elif choice == '3':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")
# =============================================================================

