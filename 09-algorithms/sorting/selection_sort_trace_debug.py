def selextionsort(num):
    n = len(num)
    i = 0
    
    while i < n:
        minnum = i
        j = i + 1
        
        while j < n:
            print("i:", i, "j:", j, "array:", num)  # 👈 ADD HERE
            
            if num[j] < num[minnum]:
                minnum = j
            j += 1
        
        num[i], num[minnum] = num[minnum], num[i]
        print("After swap →", num)  # 👈 EXTRA (very useful)
        
        i += 1
    
    return num


num = [5,4,3,2,1]
r = selextionsort(num)
print("Final:", r)