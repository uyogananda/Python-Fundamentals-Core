def linear_search(arr,n):
    for i in range(len(arr)):
        if arr[i] == n:
            return i   # index
    return -1


# Example
arr = [10, 20, 30, 40, 50]
result = linear_search(arr,n=int(input("Enter a number to search: ")))

if result != -1:
    print("Element found at index:", result+1)
else:
    print("Element not found")