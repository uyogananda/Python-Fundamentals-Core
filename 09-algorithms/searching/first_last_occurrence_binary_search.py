def first_occurrence(arr, target):
    low = 0
    high = len(arr) - 1
    answer = -1

    while low <= high:
        mid = low + (high - low) // 2

        if arr[mid] == target:
            answer = mid
            high = mid - 1

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return answer


arr = [1, 2, 2, 2, 3, 4]
target = 2

print(first_occurrence(arr, target))

def last_occurrence(arr, target):
    low = 0
    high = len(arr) - 1
    answer = -1

    while low <= high:
        mid = low + (high - low) // 2

        if arr[mid] == target:
            answer = mid
            low = mid + 1

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return answer


arr = [1, 2, 2, 2, 3, 4]
target = 2

print(last_occurrence(arr, target))