nlist = list(map(int,input("Enter value by spaces :").split()))
m = len(nlist)+1
x=sum(nlist)
no_miss=m*(m+1)//2

print("Misssing no :",no_miss-x)