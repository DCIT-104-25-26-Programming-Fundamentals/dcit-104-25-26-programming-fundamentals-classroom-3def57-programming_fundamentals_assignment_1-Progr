# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 3
# Topic: Lists (Arrays), Loops, and Functions
# =============================================================================
#
# TASK: Array Statistics Calculator
#
# Write a Python program that reads a collection of numbers from the user
# and computes key statistical values using separate functions.
#
# -----------------------------------------------------------------------------
# EXPECTED INPUT / OUTPUT EXAMPLE
# -----------------------------------------------------------------------------
#
#   How many numbers? 5
#   Enter number 1: 4
#   Enter number 2: 7
#   Enter number 3: 2
#   Enter number 4: 9
#   Enter number 5: 1
#
#   Results:
#   Sum:     23
#   Average: 4.6
#   Maximum: 9
#   Minimum: 1
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - You MUST implement each calculation in its own function (see scaffold).
# - You may NOT use Python's built-in sum(), max(), or min() functions.
#   Implement the logic yourself using loops inside each function.
# - N must be a positive integer. If the user enters 0 or a negative
#   number, print an error message and stop.
#

# =============================================================================
# YOUR CODE BELOW — remove the # symbols from the scaffold and fill it in
# =============================================================================

def calculate_sum(nums):
    total = 0
    for n in nums:
        total += n
    return total


def calculate_average(nums):
    if not nums:
        return 0
    return calculate_sum(nums) / len(nums)


def calculate_maximum(nums):
    if not nums:
        return None
    hi = nums[0]
    for n in nums:
        if n > hi:
            hi = n
    return hi


def calculate_minimum(nums):
    if not nums:
        return None
    lo = nums[0]
    for n in nums:
        if n < lo:
            lo = n
    return lo


def main():
    try:
        count = int(input("How many numbers? "))
    except ValueError:
        print("Error: invalid number of elements.")
        return

    if count <= 0:
        print("Error: number of elements must be a positive integer.")
        return

    numbers = []
    for i in range(1, count + 1):
        while True:
            try:
                val = float(input(f"Enter number {i}: "))
                # Convert to int if it's a whole number (e.g. 5.0 -> 5)
                if val.is_integer():
                    val = int(val)
                numbers.append(val)
                break
            except ValueError:
                print("Invalid input, please enter a valid number.")

    total = calculate_sum(numbers)
    avg = calculate_average(numbers)
    hi = calculate_maximum(numbers)
    lo = calculate_minimum(numbers)

    print("\nResults:")
    print(f"Sum:     {total}")
    print(f"Average: {avg}")
    print(f"Maximum: {hi}")
    print(f"Minimum: {lo}")


if __name__ == "__main__":
    main()