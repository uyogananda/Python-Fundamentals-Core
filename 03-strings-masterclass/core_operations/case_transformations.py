#Convert to upper

s=input()

Result =""

for ch in s:
    if "a"<=ch<="z":
        Result+=chr(ord(ch)-32)
    else:
        Result+=ch

print(Result)

#converto lower


s=input()

Result =""

for ch in s:
    if "A"<=ch<="Z":
        Result+=chr(ord(ch)+32)
    else:
        Result+=ch

print(Result)

#togle ch case
s=input()

Result =""

for ch in s:
    if "A"<=ch<="Z":
        Result+=chr(ord(ch)+32)
    elif "a"<=ch<="z":
        Result+=chr(ord(ch)-32)
    else:
        Result+=ch
print(Result)

