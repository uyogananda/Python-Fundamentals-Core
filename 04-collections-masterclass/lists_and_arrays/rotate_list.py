n = list(map(int,input("Enter values by space :").split()))
k = int(input("Rotate val: "))%len(n)
result=n[k:]+n[:k]
print("After rotated :",result)
        