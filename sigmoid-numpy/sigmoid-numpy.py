import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    # Write code here
    x_list = np.array(x, dtype = float)
    sigmoid = 1 / (1 + np.exp(-x_list))

    # return the value
    return sigmoid