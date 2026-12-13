s=(input())

result=""

for ch in s:
    if result=="" or ch!=result[-1]:
        result+=ch
        
print(result) 