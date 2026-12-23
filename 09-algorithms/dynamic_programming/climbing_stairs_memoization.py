def climb(n, memo=None):
    if memo is None:
        memo = {}

    if n <= 2:
        return n

    if n in memo:
        return memo[n]

    memo[n] = climb(n - 1, memo) + climb(n - 2, memo)

    return memo[n]

print(climb(5))