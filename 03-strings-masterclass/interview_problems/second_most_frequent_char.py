s=input()

freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1
print(freq)

high=0
second=0
secfreq=""

for ch in freq:
    if freq[ch]>high:
        second=high
        high=freq[ch]
    elif freq[ch]>second:
        second=freq[ch]
for ch in freq:
    if freq[ch]==second:
        secfreq=ch
        break

print(secfreq)


