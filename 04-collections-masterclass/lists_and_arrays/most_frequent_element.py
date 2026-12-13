s=[1,2,3,3,3,1,2]

mostfreq=s[0]
maxcount=s.count(s[0])

for num in s:
    count=s.count(num)
    if count>maxcount:
        maxcount=count
        mostfreq=num
print(mostfreq)




 