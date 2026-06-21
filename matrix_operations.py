import numpy as np

print("===== MATRIX OPERATIONS TOOL =====")

# Matrix size
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

print("\nEnter elements for Matrix A:")
A = np.array([
    [int(input(f"A[{i}][{j}] = ")) for j in range(cols)]
    for i in range(rows)
])

print("\nEnter elements for Matrix B:")
B = np.array([
    [int(input(f"B[{i}][{j}] = ")) for j in range(cols)]
    for i in range(rows)
])

print("\nMatrix A:")
print(A)

print("\nMatrix B:")
print(B)

# Addition
print("\n===== ADDITION =====")
print(A + B)

# Subtraction
print("\n===== SUBTRACTION =====")
print(A - B)

# Multiplication
print("\n===== MULTIPLICATION =====")
print(np.dot(A, B))

# Transpose
print("\n===== TRANSPOSE OF MATRIX A =====")
print(A.T)

print("\n===== TRANSPOSE OF MATRIX B =====")
print(B.T)

# Determinant (Square matrix only)
if rows == cols:
    print("\n===== DETERMINANT =====")
    print("Determinant of A =", np.linalg.det(A))
    print("Determinant of B =", np.linalg.det(B))
else:
    print("\nDeterminant cannot be calculated for non-square matrices.")