s=input()
unitostr=[]
for ch in s:
    unitostr.append(ord(ch))
    print(ch ," - ",ord(ch))
for i in unitostr:
    print(i,"-",chr(i))