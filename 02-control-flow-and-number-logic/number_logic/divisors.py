n=int(input("Enter a no :"))

for num in range(1,n+1):
    if n%num==0:
        print(num,end=" ")