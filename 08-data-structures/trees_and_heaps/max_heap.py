class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self._heapify_up()

    def _heapify_up(self):
        index = len(self.heap) - 1

        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] <= self.heap[parent]:
                break

            self.heap[index], self.heap[parent] = \
                self.heap[parent], self.heap[index]

            index = parent

    def get_max(self):
        if not self.heap:
            return None

        return self.heap[0]

    def extract_max(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        maximum = self.heap[0]

        self.heap[0] = self.heap.pop()

        self._heapify_down()

        return maximum

    def _heapify_down(self):
        index = 0

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index

            if left < len(self.heap) and \
               self.heap[left] > self.heap[largest]:
                largest = left

            if right < len(self.heap) and \
               self.heap[right] > self.heap[largest]:
                largest = right

            if largest == index:
                break

            self.heap[index], self.heap[largest] = \
                self.heap[largest], self.heap[index]

            index = largest


# Example
heap = MaxHeap()

for value in [10, 5, 20, 2, 15]:
    heap.insert(value)

print(heap.heap)
print("Maximum:", heap.get_max())
print("Extracted:", heap.extract_max())
