n = list(map(int,input("Enter values : ").split()))
even =[]
odd =[]
m=len(n)
for i in range(1,m+1):
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print("Evem no :",even)
print("Odd no :",odd)

#count

even = sum(1 for x in n if x%2==0)
odd = len(n)-even
print(f"Even : {even} Odd :{odd}")