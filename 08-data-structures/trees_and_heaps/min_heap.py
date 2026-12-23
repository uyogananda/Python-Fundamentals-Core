class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self._heapify_up()

    def _heapify_up(self):
        index = len(self.heap) - 1

        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] >= self.heap[parent]:
                break

            self.heap[index], self.heap[parent] = \
                self.heap[parent], self.heap[index]

            index = parent

    def get_min(self):
        if not self.heap:
            return None

        return self.heap[0]

    def extract_min(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        minimum = self.heap[0]

        self.heap[0] = self.heap.pop()

        self._heapify_down()

        return minimum

    def _heapify_down(self):
        index = 0

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < len(self.heap) and \
               self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < len(self.heap) and \
               self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = \
                self.heap[smallest], self.heap[index]

            index = smallest


# Example
heap = MinHeap()

heap.insert(10)
heap.insert(5)
heap.insert(20)
heap.insert(2)

print(heap.heap)
print("Minimum:", heap.get_min())
print("Extracted:", heap.extract_min())
print(heap.heap)
