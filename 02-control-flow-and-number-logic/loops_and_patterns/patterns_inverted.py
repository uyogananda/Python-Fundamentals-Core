n =5
for i in range(n,0,-1):
    spaces = " "*(n-i)
    stars ="*"*i
    print(spaces,stars)


n =5
for i in range(1,n+1):
    spaces = " "*(n-i)
    stars ="*"*i
    print(spaces,stars)

n=5
for i in range(1,n+1):
    for j in range(i):
        print(i,end=" ")
    print()

n=5
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

n=4
num=1
for i in range(1,n+1):
    for j in range(i):
        print(num,end=" ")
        num+=1
    print()

n = 5
for i in range(n):
    for j in range(n):
        print(((i+j)%2),end=" ")
    print()

n =9
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j ==0 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()

n =5
for i in range(n):
    ch = chr(97+i)
    for j in range(i+1):
        print(ch,end=" ")
    print() #a

n=5 
for i in range(1,n+1):
    for j in range(i):
        print(chr(97+j),end=" ")
    print() #abcd