def bsortwl(num):
    n=len(num)
    i=0
    while i<n:
         j=0
         while j<n-i-1:
             if num[j]>num[j+1]:
                num[j],num[j+1]=num[j+1],num[j]
             j+=1

         i+=1
    return num

num = [2,3,66,5,44,2,1]

r=bsortwl(num)
print(r)