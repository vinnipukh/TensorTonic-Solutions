import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    res = [[]for _ in range(len(A[0]))]
    for i in range(0,len(A)):
        for j in range(0,len(A[0])):
            res[j].append(A[i][j])  
    return np.array(res)
