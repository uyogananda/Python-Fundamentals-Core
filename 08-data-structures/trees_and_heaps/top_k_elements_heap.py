import heapq


def top_k(numbers, k):
    heap = []

    for number in numbers:

        if len(heap) < k:
            heapq.heappush(heap, number)

        elif number > heap[0]:
            heapq.heapreplace(heap, number)

    return heap


# Example
numbers = [10, 5, 20, 8, 15, 30, 25]

k = 3

print(top_k(numbers, k))