m = list(map(int, input("List 1 :").split()))
n = list(map(int, input("List 2 :").split()))

common = [x for x in m if x in n]
print("Intersection Values :",common)
