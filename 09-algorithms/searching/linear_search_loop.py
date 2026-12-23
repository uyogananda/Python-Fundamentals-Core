def search(nums,n):
    for i in range(len(nums)):
        if nums[i]==n:
            return i
    return -1

nums =[1,3,4,5,6,7,9]
print(nums)
n=int(input("enter a search value :" ))

result =search(nums,n)

if result !=-1:
    print("found at ",result+1)
else:
    print("not found")