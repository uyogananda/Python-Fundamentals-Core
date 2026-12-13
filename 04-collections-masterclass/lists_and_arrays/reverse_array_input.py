arr=[]
for i in range(5):
  n=int(input("enter values into the array :"))
  arr.append(n)
print(arr)

m=len(arr)
for i in range(m//2):
  temp=arr[i]
  arr[i]=arr[n-i-1]
  arr[n-i-1]=temp


for i in arr:
  print(i,end=" ")

