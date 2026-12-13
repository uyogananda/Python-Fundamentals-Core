n = input("Enter a string :")
freq ={}
for i in n:
    freq[i]=freq.get(i,0)+1
    most=max(freq,key=freq.get)
print(f"Most repeated : {repr(most)} ({freq[most]}) times")


from collections import Counter

s = input()
freq = Counter(s)

print(freq)
print(freq.most_common(1))