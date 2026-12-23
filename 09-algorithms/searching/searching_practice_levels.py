# ============================================================
# SEARCHING PRACTICE SET
# Level 1 → Level 5
# ============================================================


# ------------------------------------------------------------
# LEVEL 1 — Linear Search
# ------------------------------------------------------------
def linear_search(numbers, target):
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i

    return -1


# ------------------------------------------------------------
# LEVEL 1 — Binary Search
# Array must be sorted
# ------------------------------------------------------------
def binary_search(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if numbers[mid] == target:
            return mid

        elif numbers[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1


# ------------------------------------------------------------
# LEVEL 2 — First Occurrence
# ------------------------------------------------------------
def first_occurrence(numbers, target):
    left = 0
    right = len(numbers) - 1

    answer = -1

    while left <= right:
        mid = left + (right - left) // 2

        if numbers[mid] == target:
            answer = mid

            # Search further left
            right = mid - 1

        elif numbers[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return answer


# ------------------------------------------------------------
# LEVEL 2 — Last Occurrence
# ------------------------------------------------------------
def last_occurrence(numbers, target):
    left = 0
    right = len(numbers) - 1

    answer = -1

    while left <= right:
        mid = left + (right - left) // 2

        if numbers[mid] == target:
            answer = mid

            # Search further right
            left = mid + 1

        elif numbers[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return answer


# ------------------------------------------------------------
# LEVEL 3 — Lower Bound
#
# First index where numbers[index] >= target
# ------------------------------------------------------------
def lower_bound(numbers, target):
    left = 0
    right = len(numbers)

    while left < right:
        mid = left + (right - left) // 2

        if numbers[mid] >= target:
            right = mid
        else:
            left = mid + 1

    return left


# ------------------------------------------------------------
# LEVEL 3 — Upper Bound
#
# First index where numbers[index] > target
# ------------------------------------------------------------
def upper_bound(numbers, target):
    left = 0
    right = len(numbers)

    while left < right:
        mid = left + (right - left) // 2

        if numbers[mid] > target:
            right = mid
        else:
            left = mid + 1

    return left


# ------------------------------------------------------------
# LEVEL 5 — Search Range
#
# Returns:
# [first occurrence, last occurrence]
# ------------------------------------------------------------
def search_range(numbers, target):
    first = first_occurrence(numbers, target)

    if first == -1:
        return [-1, -1]

    last = last_occurrence(numbers, target)

    return [first, last]


# ============================================================
# TEST DATA
# ============================================================

numbers = [1, 2, 2, 2, 3, 4, 4, 5]


# ------------------------------------------------------------
# LEVEL 1
# ------------------------------------------------------------
print("LEVEL 1")
print("Linear search for 3:", linear_search(numbers, 3))
print("Binary search for 3:", binary_search(numbers, 3))


# ------------------------------------------------------------
# LEVEL 2
# ------------------------------------------------------------
print("\nLEVEL 2")
print("First occurrence of 2:", first_occurrence(numbers, 2))
print("Last occurrence of 2:", last_occurrence(numbers, 2))


# ------------------------------------------------------------
# LEVEL 3
# ------------------------------------------------------------
print("\nLEVEL 3")
print("Lower bound of 2:", lower_bound(numbers, 2))
print("Upper bound of 2:", upper_bound(numbers, 2))


# ------------------------------------------------------------
# LEVEL 4
# ------------------------------------------------------------
print("\nLEVEL 4")

first_2 = first_occurrence(numbers, 2)
last_2 = last_occurrence(numbers, 2)

first_4 = first_occurrence(numbers, 4)
last_4 = last_occurrence(numbers, 4)

number_of_2s = last_2 - first_2 + 1

print("First occurrence of 2:", first_2)
print("Last occurrence of 2:", last_2)
print("Number of 2s:", number_of_2s)

print("First occurrence of 4:", first_4)
print("Last occurrence of 4:", last_4)


# ------------------------------------------------------------
# LEVEL 5
# ------------------------------------------------------------
print("\nLEVEL 5")

print("Search range for 2:", search_range(numbers, 2))