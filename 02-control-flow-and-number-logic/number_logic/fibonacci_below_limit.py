n = int(input("Enter number: "))

a = 0
b = 1

while b <= n:
    a, b = b, a + b

print("Last Fibonacci number <=", n, "is:", a)