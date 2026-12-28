def bell(n):
    """
    Compute the n-th Bell number using the Bell triangle.

    The n-th Bell number is used to count the number of equivalence
    relations on a set of cardinality n or,
    equivalently, the number of partitions it admits.

    Runs in O(n^2)

    :param n: a natural number
    :return: the n-th Bell number
    """
    if n < 0:
        raise ValueError('n must be non-negative.')
    if n <= 1:
        return 1
    a = [1]
    for _ in range(2, n+1):
        b = [0] * (len(a)+1)
        b[0] = a[-1]
        for i in range(len(a)):
            b[i+1] = b[i] + a[i]
        a = b
    return a[-1]

if __name__ == '__main__':
    print(bell(5))