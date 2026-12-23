class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, value):

        self.stack.append(value)

        if not self.min_stack:
            self.min_stack.append(value)

        elif value <= self.min_stack[-1]:
            self.min_stack.append(value)

        else:
            self.min_stack.append(self.min_stack[-1])

    def pop(self):

        if not self.stack:
            return None

        self.min_stack.pop()
        return self.stack.pop()

    def peek(self):

        if not self.stack:
            return None

        return self.stack[-1]

    def get_min(self):

        if not self.min_stack:
            return None

        return self.min_stack[-1]


stack = MinStack()

stack.push(5)
stack.push(2)
stack.push(8)
stack.push(1)

print("Top:", stack.peek())
print("Minimum:", stack.get_min())

stack.pop()

print("Minimum after pop:", stack.get_min())