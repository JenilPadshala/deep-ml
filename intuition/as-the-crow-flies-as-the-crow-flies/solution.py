def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    n = len(a)
    squareSum = 0
    for i in range (0, n):
        squareSum += (a[i] - b[i])**2
    
    return squareSum**(1/2)