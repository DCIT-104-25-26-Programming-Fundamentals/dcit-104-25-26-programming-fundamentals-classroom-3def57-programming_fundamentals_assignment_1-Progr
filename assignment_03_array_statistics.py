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
# Name: Isabella Naa Dedei Godson-Amamoo
# ID: 22488850
# Department: Computer Science
# Dalente: 26th June,2026
# Assignment Three

#arrays_statistics
def array_statistics():
    num1=int(input("Enter number 1: "))
    num2=int(input("Enter number 2: "))
    num3=int(input("Enter number 3: "))
    num4=int(input("Enter number 4: "))
    num5=int(input("Enter number 5: "))
    array=[num1,num2,num3,num4,num5]
    return array

def sum(array):
    total=0
    for i in array:
        total+=i
    return total

def mean(array):
    total=sum(array)
    length=len(array)
    average=total/length
    return average

def max(array):
    num=array[0]
    for i in array:
        if (i>num):
            num=i
    return num

def min(array):
    num=array[0]
    for i in array:
        if (i<num):
            num=i
    return num

def results():
    array=array_statistics()
    print("Results")
    print(f"Sum is : {sum(array)}")
    print(f"Average is : {mean(array)}")
    print(f"Maximum is : {max(array)}")
    print(f"Minimum is: {min(array)}")

results()

