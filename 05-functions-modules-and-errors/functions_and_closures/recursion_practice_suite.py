
#sum of numbers 
def sum_n(n):
    if n == 0:
        return 0

    return n + sum_n(n - 1)

print(sum_n(5))

#sum of digits
def sum_digits(n):
    if n == 0:
        return 0

    return (n % 10) + sum_digits(n // 10)

print(sum_digits(12345))


#reverse a string
def reverse_string(text):
    if len(text) <= 1:
        return text

    return reverse_string(text[1:]) + text[0]

print(reverse_string("Python"))

# Palindrome checking
def is_palindrome(text, left, right):
    if left >= right:
        return True

    if text[left] != text[right]:
        return False

    return is_palindrome(text, left + 1, right - 1)

text = "madam"

print(is_palindrome(text, 0, len(text) - 1))

#max array

numbers = [7, 2, 9, 4, 5]
def find_max(numbers, index):
    if index == len(numbers) - 1:
        return numbers[index]

    max_rest = find_max(numbers, index + 1)

    return max(numbers[index], max_rest)

find_max(numbers, 0)

#GCD

def gcd(a, b):
    if b == 0:
        return a

    return gcd(b, a % b)

gcd(48, 18)

#Recursive Binaray Search

def binary_search(numbers, target, low, high):
    if low > high:
        return -1

    middle = (low + high) // 2

    if numbers[middle] == target:
        return middle

    if target < numbers[middle]:
        return binary_search(
            numbers,
            target,
            low,
            middle - 1
        )

    return binary_search(
        numbers,
        target,
        middle + 1,
        high
    )

numbers = [2, 4, 7, 10, 15, 19, 25]

index = binary_search(
    numbers,
    15,
    0,
    len(numbers) - 1
)

print(index)

#REcusrsive Array Traversal

def print_array(numbers, index):
    if index == len(numbers):
        return

    print(numbers[index])

    print_array(numbers, index + 1)

print_array([10, 20, 30, 40], 0)

#Recursive Traversal Reversal

def print_reverse(numbers, index):
    if index < 0:
        return

    print(numbers[index])

    print_reverse(numbers, index - 1)

print_reverse([10, 20, 30, 40], 3)