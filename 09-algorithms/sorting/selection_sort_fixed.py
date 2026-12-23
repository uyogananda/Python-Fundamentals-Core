def selectionsort(nums):
    for i in range(7):
        minpos=i
        for j in range(i,7):
            if nums[j]<nums[minpos]:
                minpos=j
        temp = nums[i]
        nums[i]=nums[minpos]
        nums[minpos]=temp



nums =[2,4,5,6,3,0,1]
selectionsort(nums)
print(nums)
