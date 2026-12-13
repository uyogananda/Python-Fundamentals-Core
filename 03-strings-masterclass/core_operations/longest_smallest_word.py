s = input("Enter sentence :").split()
longest = s[0]

for word in s:
    if word>longest:
        longest=word

print(longest)

#for smallest

s = input("Enter sentence :").split()
smallest = s[0]

for word in s:
    if word<smallest:
        longest=word

print(smallest)