s=input()
frequency ={}
for ch in s:
    if ch in frequency:
        frequency[ch]+=1
    else:
        frequency[ch]=1
for ch in frequency:
    print(ch,"-",frequency[ch])

#most freq ch

s=input()
freq={}
high_freq=""

for ch in s:
    freq[ch]=freq.get(ch,0)+1

most_ch=""
max_high=0

for ch in freq:
    if freq[ch]>max_high:
        max_high=freq[ch]
        most_ch=ch


print(most_ch)

#least freq ch

s=input()
freq={}
high_freq=""

for ch in s:
    freq[ch]=freq.get(ch,0)+1

least_ch=""
max_low=float("inf")

for ch in freq:
    if freq[ch]<max_low:
        max_low=freq[ch]
        least_ch=ch


print(least_ch)


#first non repeating ch

s=input()
freq={}

for ch in s:
    freq[ch]=freq.get(ch,0)+1

for ch in freq:
    if freq[ch]==1:
        nonrepeatch=ch
        print(nonrepeatch)

        break


#find the first repeating ch

s=input()
freq={}

for ch in s:
    freq[ch]=freq.get(ch,0)+1
for ch in freq:
    if freq[ch]>1:
        firstrepeatch=ch
        print(firstrepeatch)
        break

#rm dupl ch while preserving order 

s=input()
freq={}

for ch in s:
    freq[ch]=freq.get(ch,0)
for ch in freq:
    print(ch,end="")


