# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 6
# Topic: Loops and Functions
# =============================================================================
#
# TASK: Multiplication Table Generator
#
# Write a Python program that generates multiplication tables using loops
# and functions.
#
# -----------------------------------------------------------------------------
# PART A — Single Table
# -----------------------------------------------------------------------------
# - Ask the user to enter a number.
# - Print the multiplication table for that number from 1 to 12.
#
# Expected output (if user enters 5):
#
#   Multiplication Table for 5:
#   5  x  1  =  5
#   5  x  2  =  10
#   5  x  3  =  15
#   ...
#   5  x  12 =  60
#
# -----------------------------------------------------------------------------
# PART B — Bonus: Tables from 1 to N
# -----------------------------------------------------------------------------
# - Ask the user to enter a number N.
# - Print the full multiplication table for every number from 1 to N.
# - Add a separator line (e.g. "---") between each table.
#
# Expected output (if user enters 3):
#
#   Multiplication Table for 1:
#   1  x  1  =  1
#   ...
#   1  x  12 =  12
#   ---------------------------
#   Multiplication Table for 2:
#   2  x  1  =  2
#   ...
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - N must be a positive integer. If the user enters an invalid value,
#   print an error message and stop.
# - Each part must be in its own function (see scaffold below).
# - Complete Part A before attempting Part B.
#

#
# =============================================================================
def print_single_table(n):
    """
    Print the multiplication table for a single number (1 to 12).
    
    
    Args:
        n: The number for which to generate the multiplication table
        
    Returns:
        True if successful, False if invalid input
    """
    # Validate that n is a positive integer
    if n <= 0:
        print("Error: Please enter a positive integer.")
        return False
    
    # Print the header
    print(f"\nMultiplication Table for {n}:")
    
    # Generate and print the table using a loop
    for i in range(1, 13):
        product = n * i
        print(f"{n}  x  {i:2d}  =  {product:3d}")
    
    return True


def print_multiple_tables(n):
    """
    Print multiplication tables for all numbers from 1 to N.
    
    Args:
        n: The maximum number for which to generate tables
        
    Returns:
        True if successful, False if invalid input
    """
    # Validate that n is a positive integer
    if n <= 0:
        print("Error: Please enter a positive integer.")
        return False
    
    # Generate tables for each number from 1 to n
    for num in range(1, n + 1):
        # Print the header
        print(f"\nMultiplication Table for {num}:")
        
        # Generate and print the table using a loop
        for i in range(1, 13):
            product = num * i
            print(f"{num}  x  {i:2d}  =  {product:3d}")
        
        # Print separator between tables (except after the last one)
        if num < n:
            print("-" * 27)
    
    return True


# Main block
if __name__ == "__main__":
    while True:
        print("\n" + "="*50)
        print("MULTIPLICATION TABLE GENERATOR")
        print("="*50)
        print("1. Single Multiplication Table")
        print("2. Multiple Multiplication Tables (1 to N)")
        print("3. Exit")
        print("="*50)
        
        choice = input("Choose an operation (1-3): ").strip()
        
        if choice == '1':
            # Part A: Single table
            print("\n--- SINGLE MULTIPLICATION TABLE ---")
            try:
                n = int(input("Enter a number: "))
                print_single_table(n)
            except ValueError:
                print("Error: Please enter a valid integer.")
        
        elif choice == '2':
            # Part B: Multiple tables
            print("\n--- MULTIPLE MULTIPLICATION TABLES ---")
            try:
                n = int(input("Enter the maximum number: "))
                print_multiple_tables(n)
            except ValueError:
                print("Error: Please enter a valid integer.")
        
        elif choice == '3':
            print("Goodbye!")
            break

# =============================================================================

