n = input("Enter a string :")
vowels = 'aeiouAEIOU'
count=sum(1 for ch in n if ch in vowels)
print(count)