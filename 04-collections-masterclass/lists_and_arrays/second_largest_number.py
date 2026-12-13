lst = list(map(int, input("Enter numbers :").split()))
unique =sorted(set(lst),reverse=True)

print("Second largest no :", unique[1] if len(unique)>=2 else "Not enough Unique numbers ")


lst = list(map(int, input("Enter numbers: ").split()))
unique = sorted(set(lst), reverse=True)
if len(unique) >= 2:
    print("Second largest:", unique[1])
else:
    print("Not enough unique numbers")


#another

n = list(map(int,input("Enter numbers :").split()))
q = sorted(n)
print(q[-2])