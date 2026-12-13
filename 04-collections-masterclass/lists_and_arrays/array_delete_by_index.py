l = int(input("enter a length of array"))
arr = []
for i in range(l):
    val = int(input("enter values :"))
    arr.append(val)

m=int(input("enter index value for delete:- "))
index =m
n=len(arr)
for i in range(index,n-1):
    arr[i]=arr[i+1]

n=n-1
for i in range(n):
    print(arr[i],end=" ")


