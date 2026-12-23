def selextionsort(num):
    n=len(num)
    i=0
    while i<n:
        minnum=i
        j=i+1
        while j<n:
            if num[j]<num[minnum]:
                minnum=j
            j+=1
        num[i],num[minnum]=num[minnum],num[i]

        i+=1
    return num

num =[0,3,4,5,1,2]
r=selextionsort(num)
print(r)