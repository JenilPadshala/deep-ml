import numpy as np


def describe_array(data):
    """Return a dict with the shape, ndim, size and dtype kind of data."""
    arr = np.array(data)
    dict_data = {
        "shape" : arr.shape,
        "ndim" : arr.ndim,
        "size" : arr.size,
        "kind" : arr.dtype.kind
    }
    return dict_data


def constant_array(rows, cols, value):
    """Return a (rows, cols) float array filled with value."""
    return np.full([rows,cols], value, float)


def diagonal_array(values):
    """Return an (n, n) float array with values on the main diagonal."""
    return np.diag(values).astype(float)
    
