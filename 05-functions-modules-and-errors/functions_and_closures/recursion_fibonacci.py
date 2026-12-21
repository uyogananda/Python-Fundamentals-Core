def fib(n):
    if n<=1 : return n
    else:
        return (n-1)+(n-2)
m = int(input("value :"))
for i in range(m):
    print(fib(i),end=" ")