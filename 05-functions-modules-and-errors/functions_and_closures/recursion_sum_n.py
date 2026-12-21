def sum_n(n):
    if n==1:
        return 1
    else :
        return n+sum_n(n-1)
n = int(input("enter a value :- "))
print(sum_n(n))