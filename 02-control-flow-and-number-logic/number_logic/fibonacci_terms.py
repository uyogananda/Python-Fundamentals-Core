def fib():
    a,b=0,1
    n=int(input("enter the number of terms: "))

    for i in range(n):
        c=a+b
        a=b
        b=c
        print(c,end=" ")
    print()
    print('last fibonoccci number is :',b)
    while b<=n:
        a,b=b,a+b
    print("Last Fibonacci number <=", n, "is:", a)
fib()
