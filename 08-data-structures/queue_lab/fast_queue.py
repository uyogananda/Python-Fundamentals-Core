class FastQueue:

    def __init__(self):
        self.items = []
        self.front = 0

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):
        if self.front >= len(self.items):
            raise IndexError("Queue is empty")

        value = self.items[self.front]
        self.front += 1

        return value

    def peek(self):
        if self.front >= len(self.items):
            raise IndexError("Queue is empty")

        return self.items[self.front]

    def is_empty(self):
        return self.front >= len(self.items)

    def size(self):
        return len(self.items) - self.front

from collections import deque

class Queue:

    def __init__(self):
        self.items = deque()

    def enqueue(self, value):
        self.items.append(value)

    def dequeue(self):
        if not self.items:
            raise IndexError("Queue is empty")

        return self.items.popleft()

    def peek(self):
        if not self.items:
            raise IndexError("Queue is empty")

        return self.items[0]

    def is_empty(self):
        return not self.items

    def size(self):
        return len(self.items)