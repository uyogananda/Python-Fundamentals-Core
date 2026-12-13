s="cdba"

slist =list(s)

for i in range(len(slist)):
    minindex=i
    for j in range(i+1,len(slist)):
        if slist[j]<slist[minindex]:
            minindex=j

    slist[i] ,slist[minindex]=slist[minindex],slist[i]
result =""

for ch in slist:

    result+=ch
print(result)