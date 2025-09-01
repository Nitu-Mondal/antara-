# matrix_operations.py

def add_matrices(A, B):
    if not are_same_size(A, B):
        raise ValueError("Matrices must be of same dimensions to add.")
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def multiply_matrices(A, B):
    if len(A[0]) != len(B):
        raise ValueError("Number of columns in A must equal number of rows in B.")
    result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]
    return result

def are_same_size(A, B):
    return len(A) == len(B) and all(len(rowA) == len(rowB) for rowA, rowB in zip(A, B))

def print_matrix(M):
    for row in M:
        print(" ".join(map(str, row)))

if __name__ == "__main__":
    A = [
        [1, 2, 3],
        [4, 5, 6]
    ]

    B = [
        [7, 8, 9],
        [10, 11, 12]
    ]

    C = [
        [1, 2],
        [3, 4],
        [5, 6]
    ]

    print("Matrix A:")
    print_matrix(A)

    print("\nMatrix B:")
    print_matrix(B)

    print("\nA + B:")
    try:
        result_add = add_matrices(A, B)
        print_matrix(result_add)
    except ValueError as e:
        print("Addition Error:", e)

    print("\nA x C:")
    try:
        result_mul = multiply_matrices(A, C)
        print_matrix(result_mul)
    except ValueError as e:
        print("Multiplication Error:", e)
