lst = list(map(int, input("Enter numbers :").split()))
n=len(lst)
for i in range(n-1): #Stars from 0 indext so we put n-1
    for j in range(0,n-1):
        if lst[j]>lst[j+1]:
            lst[j],lst[j+1]=lst[j+1],lst[j]
print("Sorted list :",lst)
