s=input()

min_char=0

left=0
right =len(s)-1

while left<right:
    if s[left]==s[right]:
        min_char+=1
    left+=1
    right-=1

print("Min Char :",min_char)
