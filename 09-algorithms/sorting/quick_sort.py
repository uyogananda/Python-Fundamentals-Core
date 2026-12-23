def quicksort(num):
    if len(num)<=1:
        return num
    pivot =num[0]
    left =[x for x in num[1:] if x<=pivot]
    right=[x for x in num[1:] if x>pivot]

    return quicksort(left)+[pivot]+quicksort(right)

num =[3,4,1,0,2,7,6]
r=quicksort(num)
print(r)
