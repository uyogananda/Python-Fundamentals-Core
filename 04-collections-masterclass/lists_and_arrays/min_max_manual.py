m = list(map(int,input("Enter values :").split()))
min = max = m[0]
for i in m[1:]:
    if i>max : max=i
    if i<min : min=i
print(f"Max : {max} Min : {min}")



#Withsort
n = sorted(m)
print(n)
print("Min ",n[0],"Max :",n[-1])

