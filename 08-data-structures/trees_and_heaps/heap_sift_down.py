class MinHeap:

    def __init__(self):
        self.heap = []

    def push(self, value):
        self.heap.append(value)
        self._sift_up(len(self.heap) - 1)

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] >= self.heap[parent]:
                break

            self.heap[index], self.heap[parent] = (
                self.heap[parent],
                self.heap[index]
            )

            index = parent

    def pop(self):
        if not self.heap:
            raise IndexError("pop from empty heap")

        if len(self.heap) == 1:
            return self.heap.pop()

        minimum = self.heap[0]

        self.heap[0] = self.heap.pop()

        self._sift_down(0)

        return minimum

    def _sift_down(self, index):
        n = len(self.heap)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2

            smallest = index

            if left < n and self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < n and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = (
                self.heap[smallest],
                self.heap[index]
            )

            index = smallest
    def peek(self):
        if not self.heap:
            raise IndexError("peek from empty heap")

        return self.heap[0]

h = MinHeap()

h.push(40)
h.push(20)
h.push(30)
h.push(10)
h.push(50)

print(h.heap)

print(h.peek())

print(h.pop())
print(h.pop())
print(h.pop())

print(h.heap)