s = "abc"
longestsubstring=[]

for length in range(1, len(s) + 1):
    for i in range(len(s) - length + 1):
        print(s[i:i + length])
        longestsubstring.append(s[i:i+length])
print("Longest SubString :",longestsubstring[-1])

s=input()
substrings=[]
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        substrings.append(s[i:j])

print(substrings)

longestsubstring =""

for ch in substrings:
    if len(ch)>len(longestsubstring):
        longestsubstring=ch

print("Longest Substring :",longestsubstring)


s = "abcabcbb"

start = 0
longest = ""

for i in range(len(s)):
    current = ""

    for j in range(i, len(s)):
        if s[j] in current:
            break

        current += s[j]

    if len(current) > len(longest):
        longest = current

print(longest)