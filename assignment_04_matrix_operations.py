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

def positive_integer(prompt):
    return int(input(prompt))


def read_matrix(rows, cols):
    matrix = []
    for i in range(rows):
        row_input = input(f"Enter row {i + 1}: ").strip().split()
        row = []
        for val in row_input:
            num = float(val)
            row.append(int(num) if num.is_integer() else num)
        matrix.append(row)
    return matrix


def print_matrix(mat):
    for row in mat:
        print(" ".join(f"{val:>5}" for val in row))


def transpose_matrix(mat):
    rows = len(mat)
    cols = len(mat[0]) if rows > 0 else 0
    res = []
    for c in range(cols):
        new_row = [mat[r][c] for r in range(rows)]
        res.append(new_row)
    return res


def add_matrices(mat_a, mat_b):
    rows = len(mat_a)
    cols = len(mat_a[0]) if rows > 0 else 0
    res = []
    for r in range(rows):
        row = [mat_a[r][c] + mat_b[r][c] for c in range(cols)]
        res.append(row)
    return res


def multiply_matrices(mat_a, mat_b):
    rows_a = len(mat_a)
    cols_a = len(mat_a[0]) if rows_a > 0 else 0
    cols_b = len(mat_b[0]) if mat_b else 0
    res = []
    for i in range(rows_a):
        row = []
        for j in range(cols_b):
            total = sum(mat_a[i][k] * mat_b[k][j] for k in range(cols_a))
            row.append(total)
        res.append(row)
    return res


def main():
    # Matrix Transpose
    rows = positive_integer("Enter number of rows: ")
    cols = positive_integer("Enter number of columns: ")
    matrix = read_matrix(rows, cols)
    print("\nOriginal Matrix:")
    print_matrix(matrix)
    print("\nTransposed Matrix:")
    print_matrix(transpose_matrix(matrix))

    # Matrix Addition
    r1 = positive_integer("\nEnter number of rows for matrix 1: ")
    c1 = positive_integer("Enter number of columns for matrix 1: ")
    mat1 = read_matrix(r1, c1)
    r2 = positive_integer("Enter number of rows for matrix 2: ")
    c2 = positive_integer("Enter number of columns for matrix 2: ")
    if r2 != r1 or c2 != c1:
        print("Error: both matrices must have the same dimensions for addition.")
        return
    mat2 = read_matrix(r2, c2)
    print("\nMatrix 1:")
    print_matrix(mat1)
    print("\nMatrix 2:")
    print_matrix(mat2)
    print("\nSum of matrices:")
    print_matrix(add_matrices(mat1, mat2))

    # Matrix Multiplication
    r_a = positive_integer("\nEnter number of rows for matrix A: ")
    c_a = positive_integer("Enter number of columns for matrix A: ")
    mat_a = read_matrix(r_a, c_a)
    r_b = positive_integer("Enter number of rows for matrix B: ")
    c_b = positive_integer("Enter number of columns for matrix B: ")
    if r_b != c_a:
        print("Error: number of columns in A must equal number of rows in B for multiplication.")
        return
    mat_b = read_matrix(r_b, c_b)
    print("\nMatrix A:")
    print_matrix(mat_a)
    print("\nMatrix B:")
    print_matrix(mat_b)
    print("\nProduct A × B:")
    print_matrix(multiply_matrices(mat_a, mat_b))


if __name__ == "__main__":
    main()
