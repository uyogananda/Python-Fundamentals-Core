class CircularQueue:

    def __init__(self, capacity):
        self.data = [None] * capacity
        self.capacity = capacity
        self.front = 0
        self.rear = 0
        self.size = 0

    def enqueue(self, value):
        if self.size == self.capacity:
            raise OverflowError("Queue is full")

        self.data[self.rear] = value
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise IndexError("Queue is empty")

        value = self.data[self.front]
        self.data[self.front] = None

        self.front = (self.front + 1) % self.capacity
        self.size -= 1

        return value

    def peek(self):
        if self.size == 0:
            raise IndexError("Queue is empty")

        return self.data[self.front]

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity