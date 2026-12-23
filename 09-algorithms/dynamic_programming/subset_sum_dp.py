def subset_sum(numbers, target):
    n = len(numbers)

    dp = [
        [False] * (target + 1)
        for _ in range(n + 1)
    ]

    dp[0][0] = True

    for i in range(1, n + 1):
        num = numbers[i - 1]

        for s in range(target + 1):

            # Don't take
            dp[i][s] = dp[i - 1][s]

            # Take
            if num <= s:
                dp[i][s] = (
                    dp[i][s]
                    or dp[i - 1][s - num]
                )

    return dp[n][target]

numbers = [3, 4, 5]

print(subset_sum(numbers, 9))