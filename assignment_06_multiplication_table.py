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


def generate_single_table(number):
    return [f"{number}  x  {i}  =  {number * i}" for i in range(1, 13)]


def generate_tables_to_n(n):
    return [(number, generate_single_table(number)) for number in range(1, n + 1)]


def read_positive_integer(prompt):
    try:
        value = int(input(prompt))
        if value <= 0:
            return None
        return value
    except ValueError:
        return None


def part_a():
    number = read_positive_integer("Enter a number: ")
    if number is None:
        print("Error: invalid input. Please enter a positive integer.")
        return
    print(f"Multiplication Table for {number}:")
    for line in generate_single_table(number):
        print(line)


def part_b():
    n = read_positive_integer("Enter a number for tables from 1 to N: ")
    if n is None:
        print("Error: invalid input. Please enter a positive integer.")
        return
    tables = generate_tables_to_n(n)
    for index, (number, lines) in enumerate(tables):
        print(f"Multiplication Table for {number}:")
        for line in lines:
            print(line)
        if index < len(tables) - 1:
            print("---------------------------")


def main():
    part_a()
    print()
    part_b()


if __name__ == "__main__":
    main()

