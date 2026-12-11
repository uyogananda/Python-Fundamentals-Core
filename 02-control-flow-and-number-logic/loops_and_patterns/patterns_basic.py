print("square pattern")

n = 4
for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()

print("right angle triangle pattern")
n = 4
for i in range(1, n+1):
    for j in range(i):
        print("*", end=" ")
    print()

print("inverted right angle triangle pattern")
n = 4
for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

print("pyramid pattern")
n = 4
for i in range(1, n+1):
    print(" " * (n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()


print("inverted pyramid pattern")
n = 4
for i in range(n, 0, -1):
    print(" " * (n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()

print("diamond pattern")
n = 4

# upper part
for i in range(1, n+1):
    print(" " * (n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()

# lower part
for i in range(n-1, 0, -1):
    print(" " * (n - i), end="")
    for j in range(i):
        print("*", end=" ")
    print()


print("number pattern")
n = 4
for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()

    
print("inverted number pattern")
n = 4
for i in range(1, n+1):
    for j in range(i):
        print(i, end=" ")
    print()

