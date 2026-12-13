s=input()
n=input()

if len(s)!=len(n):
    print("These words or not anagram")
else:
    freq ={}

    for ch in s:
        freq[ch]=freq.get(ch,0)+1
    for ch in n:
        freq[ch]=freq.get(ch,0)-1

    is_anagram=True


    for ch in freq:
        if freq[ch]!=0:
            is_anagram=False
            break

    print(is_anagram)


