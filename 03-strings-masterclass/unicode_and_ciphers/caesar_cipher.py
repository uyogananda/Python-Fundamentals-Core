s=input()

reuslt=""
shift=3

for ch in s:
    if "a" <= ch <= "z":
        work =chr((ord(ch)-ord("a")+shift)%26+ord("a"))
        reuslt+=work
    else:
        reuslt+=ch

print(reuslt)

s=input()

reuslt=""
shift=3

for ch in s:
    if "a" <= ch <= "z":
        work =chr((ord(ch)-ord("a")-shift)%26+ord("a"))
        reuslt+=work
    else:
        reuslt+=ch

print(reuslt)