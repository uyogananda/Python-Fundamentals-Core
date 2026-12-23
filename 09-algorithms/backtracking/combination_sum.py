def combination_sum(numbers, target):
    result = []
    current = []

    def backtrack(start, remaining):
        if remaining == 0:
            result.append(current.copy())
            return

        if remaining < 0:
            return

        for i in range(start, len(numbers)):
            current.append(numbers[i])

            backtrack(
                i,
                remaining - numbers[i]
            )

            current.pop()

    backtrack(0, target)

    return result


numbers=[1,2,3,4,5]
print(combination_sum(numbers,3))