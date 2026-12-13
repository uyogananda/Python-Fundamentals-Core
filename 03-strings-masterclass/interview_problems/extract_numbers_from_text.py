text = "I bought 3 apples and 20 oranges."

numbers = []
current = ""

for ch in text:
    if ch.isdigit():
        current += ch
    else:
        if current:
            numbers.append(current)
            current = ""

if current:
    numbers.append(current)

print(numbers)