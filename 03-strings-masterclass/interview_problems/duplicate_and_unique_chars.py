s=(input())
duplicate =""
freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1

for ch in freq:
    if freq[ch]>1:
        duplicate+=ch
print(duplicate)


s=(input())
unique =""
freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1

for ch in freq:
    if freq[ch]<=1:
        unique+=ch
print(unique)
