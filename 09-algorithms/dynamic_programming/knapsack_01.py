def knapsack(weights, values, capacity):
    n = len(weights)

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):

        weight = weights[i - 1]
        value = values[i - 1]

        for w in range(1, capacity + 1):

            # Don't take the item
            dp[i][w] = dp[i - 1][w]

            # Take the item if it fits
            if weight <= w:
                dp[i][w] = max(
                    dp[i][w],
                    value + dp[i - 1][w - weight]
                )

    return dp[n][capacity]

weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]

print(knapsack(weights, values, 5))