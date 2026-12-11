n=int(input("Enter >3 digit number :"))
m=int(input("Enter >3 digit number :"))

for num in range(n,m+1):
    if str(num)==str(num)[::-1]:
        print(num,end=" ")