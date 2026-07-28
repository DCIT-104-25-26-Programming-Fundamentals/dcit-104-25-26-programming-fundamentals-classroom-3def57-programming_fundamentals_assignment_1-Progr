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
def read_matrix(rows, cols):
    """
    Read a matrix from the user.
    
    Args:
        rows: Number of rows
        cols: Number of columns
        
    Returns:
        A 2D list representing the matrix
    """
    matrix = []
    for i in range(1, rows + 1):
        row = list(map(float, input(f"Enter row {i}: ").split()))
        
        # Validate that the user entered the correct number of columns
        if len(row) != cols:
            print(f"Error: Expected {cols} values, got {len(row)}.")
            return None
        
        matrix.append(row)
    
    return matrix


def display_matrix(matrix, label="Matrix"):
    """
    Display a matrix in a neat, aligned grid format.
    
    Args:
        matrix: A 2D list representing the matrix
        label: Optional label for the matrix
    """
    print(f"\n{label}:")
    for row in matrix:
        print("  ".join(f"{val:8.1f}" for val in row))


def transpose_matrix(matrix):
    """
    Compute the transpose of a matrix.
    
    Args:
        matrix: An M x N matrix
        
    Returns:
        The transposed matrix (N x M)
    """
    rows = len(matrix)
    cols = len(matrix[0])
    
    transposed = []
    for j in range(cols):
        new_row = []
        for i in range(rows):
            new_row.append(matrix[i][j])
        transposed.append(new_row)
    
    return transposed




def add_matrices(matrix_a, matrix_b):
    """
    Add two matrices element-wise.
    
    Args:
        matrix_a: An M x N matrix
        matrix_b: An M x N matrix (must be same size as matrix_a)
        
    Returns:
        The sum matrix (M x N)
    """
    rows = len(matrix_a)
    cols = len(matrix_a[0])
    
    # Validate that both matrices have the same dimensions
    if len(matrix_b) != rows or len(matrix_b[0]) != cols:
        print("Error: Matrices must have the same dimensions.")
        return None
    
    result = []
    for i in range(rows):
        new_row = []
        for j in range(cols):
            new_row.append(matrix_a[i][j] + matrix_b[i][j])
        result.append(new_row)
    
    return result


def multiply_matrices(matrix_a, matrix_b):
    """
    Multiply two matrices.
    
    Args:
        matrix_a: An M x N matrix
        matrix_b: An N x P matrix
        
    Returns:
        The product matrix (M x P)
    """
    rows_a = len(matrix_a)
    cols_a = len(matrix_a[0])
    rows_b = len(matrix_b)
    cols_b = len(matrix_b[0])
    
    # Validate that cols_a equals rows_b
    if cols_a != rows_b:
        print(f"Error: Cannot multiply {rows_a}x{cols_a} matrix by {rows_b}x{cols_b} matrix.")
        return None
    
    result = []
    for i in range(rows_a):
        new_row = []
        for j in range(cols_b):
            # Compute the dot product of row i and column j
            dot_product = 0
            for k in range(cols_a):
                dot_product += matrix_a[i][k] * matrix_b[k][j]
            new_row.append(dot_product)
        result.append(new_row)
    
    return result


# Main block
if __name__ == "__main__":
    while True:
        print("\n" + "="*50)
        print("MATRIX OPERATIONS")
        print("="*50)
        print("1. Transpose a Matrix")
        print("2. Add Two Matrices")
        print("3. Multiply Two Matrices")
        print("4. Exit")
        print("="*50)
        
        choice = input("Choose an operation (1-4): ").strip()
        
        if choice == '1':
            # Part A: Transpose
            print("\n--- TRANSPOSE A MATRIX ---")
            rows = int(input("Enter number of rows: "))
            cols = int(input("Enter number of columns: "))
            
            matrix = read_matrix(rows, cols)
            if matrix:
                display_matrix(matrix, "Original Matrix")
                transposed = transpose_matrix(matrix)
                display_matrix(transposed, "Transposed Matrix")

# =============================================================================

