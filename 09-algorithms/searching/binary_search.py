def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1


# Example
arr = [10, 20, 30, 40, 50]
result = binary_search(arr, target=int(input("Enter a number to search: ")))

if result != -1:
    print("Element found at index:", result+1)
else:
    print("Element not found")