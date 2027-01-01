import numpy as np


def multiples(step, limit):
    """Return the integer array 0, step, 2*step, ... below limit."""
    return np.arange(0, limit, step, dtype=int)


def evenly_spaced(low, high, n):
    """Return n evenly spaced floats from low to high, both included."""
    return np.linspace(low, high, num=n, endpoint=True, dtype=float)


def bin_centers(low, high, n_bins):
    """Return the midpoint of each of n_bins equal bins between low and high."""
    edges = np.linspace(low, high, n_bins + 1)
    left_edges = edges[:-1]
    right_edges = edges[1:]
    midpoints = (left_edges + right_edges)/2
    return midpoints
