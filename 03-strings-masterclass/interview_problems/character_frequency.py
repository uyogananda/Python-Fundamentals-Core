n = input("Enter a string :")
freq ={}
for i in n:
    freq[i]=freq.get(i,0)+1
for i,cnt in sorted(freq.items()):
    print(f"{repr(i)} : {cnt}",end="  ")