s=input()

result =""
count=1

for i in range(len(s)):
    if i+1<len(s) and s[i]==s[i+1]:
        count+=1
    else:
        result+=s[i]+str(count)
        count=1
print(result)

s=input()

result=""
i=0

while i<len(s):
    ch=s[i]
    num=int(s[i+1])
    result+=ch*num

    i+=2
print(result)


#different 

s=input()
freq ={}
for ch in s:
    freq[ch] = freq.get(ch,0)+1
for ch in freq:

    print(str(ch)+str(freq[ch]),end="")


