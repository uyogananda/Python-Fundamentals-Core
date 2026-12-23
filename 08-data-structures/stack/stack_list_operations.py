# Stack using Python List

stack = []

# Push
stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

# Peek
print("Top element:", stack[-1])

# Pop
element = stack.pop()
print("Popped element:", element)

print("Stack after pop:", stack)

# Check if empty
print("Is stack empty?", len(stack) == 0)

# Size
print("Stack size:", len(stack))



#u 2. Using xlass

class Stack:

    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if self.is_empty():
            return "Stack is empty"

        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return "Stack is empty"

        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


# Create stack
stack = Stack()

# Push elements
stack.push(10)
stack.push(20)
stack.push(30)

print("Stack:", stack.items)

# Peek
print("Top:", stack.peek())

# Pop
print("Popped:", stack.pop())

print("Stack after pop:", stack.items)

# Size
print("Size:", stack.size())

# Empty check
print("Is empty?", stack.is_empty())

# 3. Overflfow & UnderFlow

class FixedStack:

    def __init__(self, capacity):
        self.stack = []
        self.capacity = capacity

    def push(self, value):
        if len(self.stack) == self.capacity:
            print("Stack Overflow")
            return

        self.stack.append(value)
        print(value, "pushed")

    def pop(self):
        if len(self.stack) == 0:
            print("Stack Underflow")
            return None

        value = self.stack.pop()
        print(value, "popped")
        return value

    def peek(self):
        if len(self.stack) == 0:
            print("Stack is empty")
            return None

        return self.stack[-1]

    def display(self):
        print("Stack:", self.stack)


# Create fixed-size stack
stack = FixedStack(3)

stack.push(10)
stack.push(20)
stack.push(30)

# Overflow
stack.push(40)

stack.display()

# Pop
stack.pop()
stack.pop()
stack.pop()

# Underflow
stack.pop()

# 4. Reversed TExt 

class Stack:

    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0


def reverse_string(text):

    stack = Stack()

    # Push every character
    for char in text:
        stack.push(char)

    reversed_text = ""

    # Pop every character
    while not stack.is_empty():
        reversed_text += stack.pop()

    return reversed_text


text = "PYTHON"

print("Original:", text)
print("Reversed:", reverse_string(text))
