n=int(input("Enter no : "))
m=int(input("Enter another no :"))
print("Common Factors :")

for num in range(1,min(n,m)+1):
        if n%num==0 and m%num==0:
            print(num,end=" ")