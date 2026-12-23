def mergesort(num):
    if len(num)<=1:
        return num
    mid =len(num)//2
    left=mergesort(num[:mid])
    right=mergesort(num[mid:])
    
    return merge(left,right)
def merge(left,right):
    result=[]
    i=j=0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])

    return result

num =[5,0,3,2,0,9]
r=mergesort(num)
print(r)