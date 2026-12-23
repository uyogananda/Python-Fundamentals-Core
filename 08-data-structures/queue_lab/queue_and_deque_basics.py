queue = []

# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue:", queue)

# Front
print("Front:", queue[0])

# Dequeue
element = queue.pop(0)

print("Dequeued:", element)
print("Queue after dequeue:", queue)

# Empty
print("Is empty?", len(queue) == 0)

# Size
print("Size:", len(queue))

# Using Class

class Queue:

    def __init__(self):
        self.items = []

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):

        if self.is_empty():
            return "Queue is empty"

        return self.items.pop(0)

    def front(self):

        if self.is_empty():
            return "Queue is empty"

        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


queue = Queue()

queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)

print("Queue:", queue.items)
print("Front:", queue.front())
print("Dequeued:", queue.dequeue())
print("Size:", queue.size())
print("Is empty:", queue.is_empty())

# Using Collections

from collections import deque


queue = deque()

# Enqueue
queue.append(10)
queue.append(20)
queue.append(30)

print("Queue:", queue)

# Front
print("Front:", queue[0])

# Dequeue
print("Dequeued:", queue.popleft())

print("Queue after dequeue:", queue)

# Size
print("Size:", len(queue))

# Empty
print("Is empty:", len(queue) == 0)

