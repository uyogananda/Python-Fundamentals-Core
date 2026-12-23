class ArrayStack:

    def __init__(self, capacity):
        self.data = [None] * capacity
        self.top = -1
        self.capacity = capacity

    def push(self, value):
        if self.top == self.capacity - 1:
            raise OverflowError("Stack is full")

        self.top += 1
        self.data[self.top] = value

    def pop(self):
        if self.top == -1:
            raise IndexError("Stack is empty")

        value = self.data[self.top]
        self.data[self.top] = None
        self.top -= 1

        return value

    def peek(self):
        if self.top == -1:
            raise IndexError("Stack is empty")

        return self.data[self.top]

    def is_empty(self):
        return self.top == -1

    def size(self):
        return self.top + 1

stack = ArrayStack(3)

stack.push(10)
stack.push(20)
stack.push(30)

print(stack.peek())
print(stack.size())

print(stack.pop())
print(stack.pop())