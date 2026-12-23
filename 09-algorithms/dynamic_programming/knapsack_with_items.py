def knapsack_with_items(weights, values, capacity):
    n = len(weights)

    dp = [[0] * (capacity + 1)
          for _ in range(n + 1)]

    # Build DP table
    for i in range(1, n + 1):
        weight = weights[i - 1]
        value = values[i - 1]

        for w in range(1, capacity + 1):

            dp[i][w] = dp[i - 1][w]

            if weight <= w:
                dp[i][w] = max(
                    dp[i][w],
                    value + dp[i - 1][w - weight]
                )

    # Reconstruct selected items
    selected = []

    w = capacity

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:
            selected.append(i - 1)

            w -= weights[i - 1]

    selected.reverse()

    return dp[n][capacity], selected

weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]

value, items = knapsack_with_items(
    weights,
    values,
    5
)

print(value)
print(items)

