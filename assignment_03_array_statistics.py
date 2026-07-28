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
def calculate_sum(numbers):
    """
    Calculate the sum of all numbers in the array.
    
    Args:
        numbers: A list of numbers
        
    Returns:
        The sum of all numbers
    """
    total = 0
    for num in numbers:
        total += num
    return total


def calculate_average(numbers, total_sum):
    """
    Calculate the average of all numbers in the array.
    
    Args:
        numbers: A list of numbers
        total_sum: The sum of all numbers (to avoid recalculation)
        
    Returns:
        The average of all numbers
    """
    return total_sum / len(numbers)


def find_maximum(numbers):
    """
    Find the maximum value in the array.
    
    Args:
        numbers: A list of numbers
        
    Returns:
        The maximum value
    """
    max_value = numbers[0]
    for num in numbers:
        if num > max_value:
            max_value = num
    return max_value


def find_minimum(numbers):
    """
    Find the minimum value in the array.
    
    Args:
        numbers: A list of numbers
        
    Returns:
        The minimum value
    """
    min_value = numbers[0]
    for num in numbers:
        if num < min_value:
            min_value = num
    return min_value





# Main block
if __name__ == "__main__":
    # Get the number of values from the user
    try:
        n = int(input("How many numbers? "))
        
        # Validate that n is positive
        if n <= 0:
            print("Error: Please enter a positive integer.")
        else:
            # Read the numbers from the user
            numbers = []
            for i in range(1, n + 1):
                num = float(input(f"Enter number {i}: "))
                numbers.append(num)
            
            # Calculate statistics
            total_sum = calculate_sum(numbers)
            average = calculate_average(numbers, total_sum)
            maximum = find_maximum(numbers)
            minimum = find_minimum(numbers)
            
            # Display results
            print("\nResults:")
            print(f"Sum:     {total_sum}")
            print(f"Average: {average}")
            print(f"Maximum: {maximum}")
            print(f"Minimum: {minimum}")
    
    except ValueError:
        print("Error: Please enter valid numbers.")

        
# =============================================================================

