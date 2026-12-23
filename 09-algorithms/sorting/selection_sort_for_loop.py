def ssfl(num):
    n=len(num)
    for i in range(n):
        minnum=i
        for j in range(i+1,n):
            if num[j]<num[minnum]:
                 minnum=j
        num[i],num[minnum]=num[minnum],num[i]
    return num


num = [1,30,2,45,0,6]
r=ssfl(num)
print(r)
 