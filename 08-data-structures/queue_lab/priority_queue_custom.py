class PriorityQueue:
    def __init__(self):
        self.heap = []

    def push(self, value, priority):
        item = [priority, value]

        self.heap.append(item)

        self._heapify_up()

    def _heapify_up(self):
        index = len(self.heap) - 1

        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index][0] >= self.heap[parent][0]:
                break

            self.heap[index], self.heap[parent] = \
                self.heap[parent], self.heap[index]

            index = parent

    def pop(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()[1]

        result = self.heap[0][1]

        self.heap[0] = self.heap.pop()

        self._heapify_down()

        return result

    def _heapify_down(self):
        index = 0

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < len(self.heap) and \
               self.heap[left][0] < self.heap[smallest][0]:
                smallest = left

            if right < len(self.heap) and \
               self.heap[right][0] < self.heap[smallest][0]:
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = \
                self.heap[smallest], self.heap[index]

            index = smallest


# Example
pq = PriorityQueue()

pq.push("Task A", 3)
pq.push("Task B", 1)
pq.push("Task C", 2)

print(pq.pop())
print(pq.pop())
print(pq.pop())