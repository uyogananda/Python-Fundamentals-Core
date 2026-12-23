def permutations(numbers):
    result = []
    current = []
    used = [False] * len(numbers)

    def backtrack():
        if len(current) == len(numbers):
            result.append(current.copy())
            return

        for i in range(len(numbers)):
            if used[i]:
                continue

            used[i] = True
            current.append(numbers[i])

            backtrack()

            current.pop()
            used[i] = False

    backtrack()

    return result
numbers=[1,2,3]

print(permutations(numbers))

def permutations2(numbers):
    result = []

    def backtrack(start):
        if start == len(numbers):
            result.append(numbers.copy())
            return

        for i in range(start, len(numbers)):
            numbers[start], numbers[i] = numbers[i], numbers[start]

            backtrack(start + 1)

            numbers[start], numbers[i] = numbers[i], numbers[start]

    backtrack(0)

    return result

nnumbers =[1,2,3]
print(permutations2(numbers))