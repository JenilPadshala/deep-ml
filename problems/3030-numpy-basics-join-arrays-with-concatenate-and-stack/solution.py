import numpy as np


def add_bias_column(X):
    """Return X with a first column of ones."""
    n,d = X.shape
    one = np.ones((n,1))
    return np.concatenate((one, X), axis=1)


def join_batches(batches):
    """Return one array with the rows of every batch, in order."""
    return np.concatenate(batches, axis=0)


def make_batch(images):
    """Return an (n, height, width) array from n (height, width) arrays."""
    return np.stack(images, axis=0)
