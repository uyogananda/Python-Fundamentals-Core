def subsets(numbers):
    result = []
    current = []

    def backtrack(index):
        if index == len(numbers):
            result.append(current.copy())
            return

        # Include numbers[index]
        current.append(numbers[index])
        backtrack(index + 1)
        current.pop()

        # Exclude numbers[index]
        backtrack(index + 1)

    backtrack(0)

    return result
numbers = [1, 2, 3]

print(subsets(numbers))