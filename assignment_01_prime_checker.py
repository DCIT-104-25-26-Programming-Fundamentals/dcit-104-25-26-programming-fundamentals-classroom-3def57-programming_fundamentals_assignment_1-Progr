# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 1
# Topic: Conditional Logic, Loops, and Functions
# =============================================================================
#
# TASK: Prime Number Checker
#
# Write a Python program that checks whether a given number is prime.
#
# A prime number is a whole number greater than 1 that has no divisors
# other than 1 and itself (e.g., 2, 3, 5, 7, 11, 13 ...).
#
# -----------------------------------------------------------------------------
# EXPECTED INPUT / OUTPUT EXAMPLES
# -----------------------------------------------------------------------------
#
#   Enter a number: 7
#   7 is a prime number.
#
#   Enter a number: 10
#   10 is NOT a prime number.
#
#   Enter a number: 1
#   1 is NOT a prime number.
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - You MUST implement the logic inside a function (see scaffold below).
# - Numbers less than 2 are NOT prime — handle this inside the function.
# - The main block must call the function and print the result.
#

# =============================================================================
# YOUR CODE BELOW — remove the # symbols from the scaffold and fill it in
# =============================================================================

# Pseudocode
# n % i== 0; if i= 1 and i= n (Mathematical prime number condition)
# n % i == 0 if i !=1 and i !=n; (n=0,1,2,3...) 
# 10 % 2 ==0
# 10 % 10 ==0 
# n must be greater than 2.
# i must not be 0
#for i in range(2,x):

#Prime Checker function
def is_prime(x):
    #numbers less than 2 are ignored as they cannot be prime numbers.
    if x < 2: 
        print(f"{x} cannot be a prime number.")
        return
    else:
        # numbers not passing the condition are checked with prime number condition.
        for i in range(2,x):
          if x % i ==0:
            return f"{x} is NOT a prime number."
        return f"{x} is prime number." # numbers that do not satisfy above conditions are thus prime numbers.
        



    
    
