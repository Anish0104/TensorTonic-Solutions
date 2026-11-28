import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    x_array = np.asarray(x, dtype = float)
    y_array = np.asarray(y, dtype = float)

    product = np.multiply(x_array, y_array)
    sum = np.sum(product)

    return float(sum)
   