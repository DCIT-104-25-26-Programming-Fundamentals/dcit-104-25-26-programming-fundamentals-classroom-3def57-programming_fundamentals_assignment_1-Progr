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
# YOUR CODE BELOW — remove the # symbols from the scaffold and fill it in
# =============================================================================

def print_single_table(number):
    #Print the multiplication table for a single number from 1 to 12.
    print(f"Multiplication Table for {number}:")
    for i in range(1, 13):
        print(f"{number}  x  {i:2}  =  {number * i}")


def print_tables_up_to_n(n):
    #Print multiplication tables for every number from 1 to N.
    for num in range(1, n + 1):
        print_single_table(num)
        if num < n:  # separator between tables, not after the last one
            print("---------------------------")


def part_a():
    #Part A — Single Table
    print("=" * 50)
    print("PART A — Single Table")
    print("=" * 50)

    number = int(input("Enter a number: "))

    if number <= 0:
        print("Error: Number must be a positive integer.")
        return

    print()
    print_single_table(number)
    print()


def part_b():
    #Part B — Tables from 1 to N
    print("=" * 50)
    print("PART B — Tables from 1 to N")
    print("=" * 50)

    n = int(input("Enter a number N: "))

    if n <= 0:
        print("Error: N must be a positive integer.")
        return

    print()
    print_tables_up_to_n(n)
    print()


def main():
    print("Multiplication Table Generator")
    print("1. Single table (Part A)")
    print("2. Tables from 1 to N (Part B)")
    print("3. Run both parts")
    choice = input("\nChoose an option (1-3): ").strip()

    if choice == "1":
        part_a()
    elif choice == "2":
        part_b()
    elif choice == "3":
        part_a()
        part_b()
    else:
        print("Invalid choice. Running both parts by default.\n")
        part_a()
        part_b()


if __name__ == "__main__":
    main()