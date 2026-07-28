# =============================================================================
# PROGRAMMING FUNDAMENTALS — Assignment 4
# Topic: Multi-dimensional Arrays (2D Lists), Nested Loops, and Functions
# =============================================================================
#
# TASK: Matrix Operations
#
# Write a Python program that performs three operations on matrices (2D lists),
# each implemented in its own function.
#
# -----------------------------------------------------------------------------
# PART A — Transpose a Matrix
# -----------------------------------------------------------------------------
# - Read an M x N matrix from the user.
# - Compute and display its transpose (rows become columns, columns become rows).
#
# Example (2 x 3 input):
#
#   Original Matrix:      Transposed Matrix:
#   1  2  3               1  4
#   4  5  6               2  5
#                         3  6
#
# -----------------------------------------------------------------------------
# PART B — Add Two Matrices
# -----------------------------------------------------------------------------
# - Read two matrices of exactly the same size (M x N).
# - Compute their element-wise sum and display the result.
#   (Each position in the result = the sum of the values at that position
#    in both matrices.)
#
# -----------------------------------------------------------------------------
# PART C — Multiply Two Matrices
# -----------------------------------------------------------------------------
# - Read matrix A of size M x N and matrix B of size N x P.
#   (The number of COLUMNS in A must equal the number of ROWS in B.)
# - Compute and display the matrix product A × B (result is M x P).
#
# -----------------------------------------------------------------------------
# EXPECTED INPUT FORMAT
# -----------------------------------------------------------------------------
# When entering a row, the user types all values on one line separated by spaces:
#
#   Enter number of rows: 2
#   Enter number of columns: 3
#   Enter row 1: 1 2 3
#   Enter row 2: 4 5 6
#
# -----------------------------------------------------------------------------
# REQUIREMENTS
# -----------------------------------------------------------------------------
# - Use nested loops for all operations (no NumPy or other libraries).
# - Each operation must be in its own function (see scaffold below).
# - Display each matrix in a neat, aligned grid format.
# - Tip: Complete Part A first, then Parts B and C.
#

#
# =============================================================================
# YOUR CODE BELOW — remove the # symbols from the scaffold and fill it in
# =============================================================================

def read_matrix(rows, cols):
    #Read a matrix of size rows x cols from the user.
    matrix = []
    for i in range(rows):
        while True:
            row_input = input(f"Enter row {i + 1}: ").strip().split()
            if len(row_input) != cols:
                print(f"  Please enter exactly {cols} numbers.")
                continue
            try:
                row = [float(x) for x in row_input]
                matrix.append(row)
                break
            except ValueError:
                print("  Invalid input. Please enter numbers only.")
    return matrix


def print_matrix(matrix, title="Matrix"):
    #Display a matrix in a neat, aligned grid.
    if not matrix:
        print(f"{title}: (empty)")
        return

    print(f"{title}:")
    # Find the widest number for alignment
    max_width = 0
    for row in matrix:
        for val in row:
            max_width = max(max_width, len(f"{val:g}"))

    for row in matrix:
        line = "  ".join(f"{val:{max_width}g}" for val in row)
        print(line)
    print()


def transpose(matrix):
    #Return the transpose of the given matrix using nested loops.
    if not matrix:
        return []
    rows = len(matrix)
    cols = len(matrix[0])
    result = []
    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(matrix[i][j])
        result.append(new_row)
    return result


def add_matrices(matrix_a, matrix_b):
    #Return the element-wise sum of two matrices of the same size.
    rows = len(matrix_a)
    cols = len(matrix_a[0])
    result = []
    for i in range(rows):
        new_row = []
        for j in range(cols):
            new_row.append(matrix_a[i][j] + matrix_b[i][j])
        result.append(new_row)
    return result


def multiply_matrices(matrix_a, matrix_b):
    #Return the product of matrix_a (M x N) and matrix_b (N x P).
    m = len(matrix_a)
    n = len(matrix_a[0])
    p = len(matrix_b[0])
    result = []
    for i in range(m):
        new_row = []
        for j in range(p):
            total = 0
            for k in range(n):
                total += matrix_a[i][k] * matrix_b[k][j]
            new_row.append(total)
        result.append(new_row)
    return result


def part_a():
    #Part A — Transpose a Matrix
    print("=" * 50)
    print("PART A — Transpose a Matrix")
    print("=" * 50)

    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print("\nEnter the matrix:")
    matrix = read_matrix(rows, cols)

    print()
    print_matrix(matrix, "Original Matrix")
    transposed = transpose(matrix)
    print_matrix(transposed, "Transposed Matrix")


def part_b():
    #Part B — Add Two Matrices
    print("=" * 50)
    print("PART B — Add Two Matrices")
    print("=" * 50)

    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print("\nEnter Matrix A:")
    matrix_a = read_matrix(rows, cols)

    print("\nEnter Matrix B:")
    matrix_b = read_matrix(rows, cols)

    print()
    print_matrix(matrix_a, "Matrix A")
    print_matrix(matrix_b, "Matrix B")

    result = add_matrices(matrix_a, matrix_b)
    print_matrix(result, "Sum (A + B)")


def part_c():
    #Part C — Multiply Two Matrices
    print("=" * 50)
    print("PART C — Multiply Two Matrices")
    print("=" * 50)

    print("Matrix A (M x N):")
    m = int(input("Enter number of rows (M): "))
    n = int(input("Enter number of columns (N): "))
    print("\nEnter Matrix A:")
    matrix_a = read_matrix(m, n)

    print("\nMatrix B (N x P):")
    print(f"(N must be {n})")
    n2 = int(input("Enter number of rows (N): "))
    if n2 != n:
        print(f"Error: Rows of B must equal columns of A ({n}).")
        return
    p = int(input("Enter number of columns (P): "))
    print("\nEnter Matrix B:")
    matrix_b = read_matrix(n, p)

    print()
    print_matrix(matrix_a, "Matrix A")
    print_matrix(matrix_b, "Matrix B")

    result = multiply_matrices(matrix_a, matrix_b)
    print_matrix(result, "Product (A × B)")


def main():
    print("Matrix Operations Program")
    print("1. Transpose a Matrix")
    print("2. Add Two Matrices")
    print("3. Multiply Two Matrices")
    print("4. Run All Parts")
    choice = input("\nChoose an option (1-4): ").strip()

    if choice == "1":
        part_a()
    elif choice == "2":
        part_b()
    elif choice == "3":
        part_c()
    elif choice == "4":
        part_a()
        part_b()
        part_c()
    else:
        print("Invalid choice. Running all parts by default.")
        part_a()
        part_b()
        part_c()


if __name__ == "__main__":
    main()