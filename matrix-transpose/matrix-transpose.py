import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    n_rows = len(A)
    n_cols = len(A[0])
    output = np.empty((n_cols, n_rows))

    for i in range(n_rows):
        for j in range(n_cols):
            output[j, i] = A[i][j]
    
    return output
            
         
