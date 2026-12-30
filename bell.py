def bell(n):
    """
    Compute the n-th Bell number using the Bell triangle.

    The n-th Bell number is used to count the number of equivalence
    relations on a set of cardinality n or,
    equivalently, the number of partitions it admits.

    Runs in time complexity O(n^2) and space complexity O(n).

    :param n: a natural number
    :return: the n-th Bell number
    """
    if n < 0:
        raise ValueError('n must be non-negative.')
    if n <= 1:
        return 1

    dp = [0] * n
    dp[0] = 1
    for i in range(1, n):
        prev = dp[i-1]
        for j in range(1, i+1):
            current = dp[j-1] + prev
            dp[j-1] = prev
            prev = current
        dp[i] = prev
    return dp[-1]

if __name__ == '__main__':
    print(bell(5))