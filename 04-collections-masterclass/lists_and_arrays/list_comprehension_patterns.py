#Basic
numbers = []

for i in range(5):
    numbers.append(i)

print(numbers)

#LC
numbers = [i for i in range(5)]

print(numbers)

#ex 
#withou
squares = []

for i in range(1, 6):
    squares.append(i * i)

print(squares)

#with
squares = [i * i for i in range(1, 6)]

print(squares)

result = ["Even" if i % 2 == 0 else "Odd" for i in range(5)]

print(result)