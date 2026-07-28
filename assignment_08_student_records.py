# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 8
# Topic: Lists of Dictionaries, Loops, and Functions
# =============================================================================
#
# TASK: Student Record Management System
#
# Build a console-based program that stores and manages student information.
# Each student record must contain:
#
#   - Name   : the student's full name (text)
#   - ID     : a unique student ID number (e.g. 20240001)
#   - Scores : a list of scores from multiple assessments (e.g. [75, 88, 90])
#
# -----------------------------------------------------------------------------
# FEATURES YOUR PROGRAM MUST SUPPORT
# -----------------------------------------------------------------------------
#
#   1. Add a Student
#      - Ask the user to enter the student's name and ID.
#      - Ask how many scores to enter, then collect each score one by one.
#      - Save the student record and confirm it was added.
#
#   2. Display All Students
#      - Print a formatted table showing every student's:
#          Name, ID, individual scores, and their average score.
#      - If no students have been added yet, print a message saying so.
#
#   3. Calculate Average Score for a Specific Student
#      - Ask the user to enter a student ID.
#      - Find the student and calculate the average of their scores.
#      - Display the result. If the ID is not found, print an error message.
#
#   4. Quit
#      - End the program.
#
# -----------------------------------------------------------------------------
# HOW THE MENU SHOULD LOOK
# -----------------------------------------------------------------------------
#
#   ================================
#      STUDENT RECORD SYSTEM MENU
#   ================================
#   1. Add student
#   2. Display all students
#   3. Calculate average score
#   4. Quit
#   Enter your choice (1-4):
#
# -----------------------------------------------------------------------------
# EXPECTED INTERACTION EXAMPLE
# -----------------------------------------------------------------------------
#
#   Enter your choice (1-4): 1
#   Student name: Alice Mensah
#   Student ID: 20240001
#   How many scores? 3
#   Enter score 1: 78
#   Enter score 2: 85
#   Enter score 3: 90
#   Student "Alice Mensah" added successfully.
#
#   Enter your choice (1-4): 2
#   --------------------------------------------------
#   Name           ID          Scores         Average
#   --------------------------------------------------
#   Alice Mensah   20240001    78, 85, 90     84.33
#   --------------------------------------------------
#
#   Enter your choice (1-4): 3
#   Enter student ID: 20240001
#   Alice Mensah's average score: 84.33
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - Store all student records in a list of dictionaries.
#   Example structure:
#       student = {
#           "name": "Alice Mensah",
#           "id": 20240001,
#           "scores": [78, 85, 90]
#       }
# - Average scores should be rounded to 2 decimal places.
# - Each feature MUST be implemented in its own function (see scaffold below).
# - Handle invalid menu choices and missing student IDs gracefully.
#

# =============================================================================
# YOUR CODE BELOW — remove the # symbols from the scaffold and fill it in
# =============================================================================

def display_menu():
    #Prints the main menu interface to the console.
    print("\n================================ ")
    print("   STUDENT RECORD SYSTEM MENU")
    print("================================ ")
    print("1. Add student")
    print("2. Display all students")
    print("3. Calculate average score")
    print("4. Quit")


def add_student(student_list):
    #Prompts for student details and scores, then adds a new record.
    name = input("Student name: ").strip()
    student_id = input("Student ID: ").strip()
    
    # Input validation for the number of scores
    try:
        num_scores = int(input("How many scores? "))
        if num_scores < 0:
            print("Error: Number of scores cannot be negative.")
            return
    except ValueError:
        print("Error: Please enter a valid whole number for scores.")
        return

    scores = []
    # Collect scores one by one
    for i in range(1, num_scores + 1):
        try:
            score = float(input(f"Enter score {i}: "))
            scores.append(score)
        except ValueError:
            print("Error: Invalid score value. Aborting addition.")
            return

    # Build the dictionary and append to our main list
    student_record = {
        "name": name,
        "id": student_id,
        "scores": scores
    }
    student_list.append(student_record)
    print(f'Student "{name}" added successfully.')


def display_all_students(student_list):
    #Prints a formatted table of all student records and averages.
    if not student_list:
        print("No student records found.")
        return

    print("-" * 65)
    # Left-align text inputs and space column layouts cleanly
    print(f"{'Name':<15} {'ID':<12} {'Scores':<15} {'Average':<10}")
    print("-" * 65)

    for student in student_list:
        name = student["name"]
        sid = student["id"]
        scores = student["scores"]
        
        # Format scores as a comma-separated string
        scores_str = ", ".join(map(str, [int(s) if s.is_integer() else s for s in scores]))
        
        # Compute and round average safely
        if scores:
            avg_score = round(sum(scores) / len(scores), 2)
            avg_str = f"{avg_score:.2f}"
        else:
            avg_str = "0.00"

        print(f"{name:<15} {sid:<12} {scores_str:<15} {avg_str:<10}")
        
    print("-" * 65)


def calculate_average(student_list):
    #Finds a student by ID and prints their calculated average score.
    search_id = input("Enter student ID: ").strip()
    
    for student in student_list:
        if student["id"] == search_id:
            scores = student["scores"]
            if scores:
                avg_score = round(sum(scores) / len(scores), 2)
            else:
                avg_score = 0.00
                
            print(f"{student['name']}'s average score: {avg_score:.2f}")
            return
            
    print("Error: Student ID not found.")


def main():
    #Main application loop managing application flow.
    students = []
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        print()  # Adds clean vertical space in console
        
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all_students(students)
        elif choice == "3":
            calculate_average(students)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 4.")


# Run the application
if __name__ == "__main__":
    main()
