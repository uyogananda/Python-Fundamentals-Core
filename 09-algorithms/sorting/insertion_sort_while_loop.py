def iswl(num):
    n=len(num)
    i=1
    while i<n:
        key=num[i]
        j=i-1
        while j>=0 and num[j]>key:
            num[j+1]=num[j]

            j-=1
        num[j+1]=key
        i+=1
    return num

num =[0,9,5,6,7,3,2,1,0]
r=iswl(num)
print(r)