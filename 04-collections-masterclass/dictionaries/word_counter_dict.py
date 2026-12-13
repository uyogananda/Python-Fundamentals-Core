s=input().split()
freq ={}
for word in s:
    freq[word] = freq.get(word,0)+1
for ch in freq:

    print(ch,"->",freq[ch])

text = "Python Python Java Python C++"

words = text.split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

for word, count in frequency.items():
    print(word + ":", count)