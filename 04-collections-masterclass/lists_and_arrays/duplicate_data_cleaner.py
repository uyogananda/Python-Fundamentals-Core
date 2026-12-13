data = [1, 2, 3, 2, 4, 5, 1, 6, 3]
print(data)

duplicates =[]
cleaneswords=[]
duplifreq={}

for num in data:
    if num not in cleaneswords:
        cleaneswords.append(num)
    else:
        duplicates.append(num)

num_order=sorted(cleaneswords)

for num in data:
    duplifreq[num]=duplifreq.get(num,0)+1

countdupli=len(duplicates)

print("Original Order :",sorted(set(data)))
print("Duplicates :",duplicates)
print("After Remove duplicates :",cleaneswords)
print("Preserve Order :",num_order)
print("Count Duplicates :",countdupli)
print("Duplicate Values & Count :")
for num,counts in duplifreq.items():
    if counts>1:
        print(num ,'-' ,counts)