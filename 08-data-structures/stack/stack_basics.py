stack = []

# Push
stack.append(10)
stack.append(20)
stack.append(30)

print(stack)

# Peek
print("Top:", stack[-1])

# Pop
value = stack.pop()
print("Removed:", value)

# Current stack
print(stack)

# Empty check
if not stack:
    print("Stack is empty")
else:
    print("Stack is not empty")