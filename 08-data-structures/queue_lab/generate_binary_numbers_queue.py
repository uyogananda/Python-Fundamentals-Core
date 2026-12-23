from collections import deque


def generate_binary_numbers(n):
    queue = deque(["1"])
    result = []

    for _ in range(n):
        current = queue.popleft()

        result.append(current)

        queue.append(current + "0")
        queue.append(current + "1")

    return result

print(generate_binary_numbers(17))