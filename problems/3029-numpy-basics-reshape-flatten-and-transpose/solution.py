import numpy as np


def to_rows(x, n_cols):
    """Cut a 1D array into rows of n_cols values."""
    x_reshaped = x.reshape((-1, n_cols))
    return x_reshaped



def read_by_columns(m):
    """Return the values of a 2D array, read column by column."""
    return m.flatten(order='F')


def flatten_images(images):
    """Turn (n, height, width) into (n, height * width)."""
    return images.reshape(images.shape[0], -1)
