m = list(map(int, input("Enter numbers :").split()))
n = list(map(int, input("Enter numbers :").split()))
merged = m+n
print("Merged list :",merged)

#Remove duplictes IN MERGE

unique =[]
for i in merged:
    if i not in unique:
        unique.append(i)
print("After merging unique val :",unique)
print("Sorted :",sorted(unique))


