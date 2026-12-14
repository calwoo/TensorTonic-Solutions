import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    N, M = len(A), len(A[0])
    transposed = np.zeros((M, N))
    for i in range(N):
        for j in range(M):
            transposed[j, i] = A[i][j]
    return transposed
