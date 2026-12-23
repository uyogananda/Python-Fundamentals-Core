class Stack:

    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0


def evaluate_postfix(expression):

    stack = Stack()

    tokens = expression.split()

    for token in tokens:

        if token.isdigit():
            stack.push(int(token))

        else:
            right = stack.pop()
            left = stack.pop()

            if token == "+":
                result = left + right

            elif token == "-":
                result = left - right

            elif token == "*":
                result = left * right

            elif token == "/":
                result = left / right

            stack.push(result)

    return stack.pop()


expression = "2 3 + 4 *"

print("Expression:", expression)
print("Result:", evaluate_postfix(expression))