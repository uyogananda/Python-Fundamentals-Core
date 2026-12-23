class CircularQueue:

    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = 0
        self.size = 0

    def enqueue(self, value):

        if self.size == self.capacity:
            print("Queue Overflow")
            return

        self.queue[self.rear] = value

        self.rear = (self.rear + 1) % self.capacity
        self.size += 1

    def dequeue(self):

        if self.size == 0:
            print("Queue Underflow")
            return None

        value = self.queue[self.front]

        self.queue[self.front] = None

        self.front = (self.front + 1) % self.capacity
        self.size -= 1

        return value

    def display(self):
        print(self.queue)


queue = CircularQueue(5)

queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)
queue.enqueue(40)
queue.enqueue(50)

queue.display()

print("Dequeued:", queue.dequeue())
print("Dequeued:", queue.dequeue())

queue.enqueue(60)
queue.enqueue(70)

queue.display()