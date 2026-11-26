import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    x = np.asarray(A, dtype=int)
    result = x.T

    return result
