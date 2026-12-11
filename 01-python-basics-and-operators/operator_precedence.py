def precedence(operator):

    if operator == "+" or operator == "-":
        return 1

    if operator == "*" or operator == "/":
        return 2

    return 0


def infix_to_postfix(expression):

    stack = []
    output = []

    for char in expression:

        # Operand
        if char.isalnum():
            output.append(char)

        # Opening bracket
        elif char == "(":
            stack.append(char)

        # Closing bracket
        elif char == ")":

            while stack and stack[-1] != "(":
                output.append(stack.pop())

            stack.pop()

        # Operator
        else:

            while (
                stack
                and stack[-1] != "("
                and precedence(stack[-1]) >= precedence(char)
            ):
                output.append(stack.pop())

            stack.append(char)

    # Empty remaining operators
    while stack:
        output.append(stack.pop())

    return " ".join(output)


expression = "A+B*C"

print("Infix:", expression)
print("Postfix:", infix_to_postfix(expression))