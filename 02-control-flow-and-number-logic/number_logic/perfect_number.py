n=int(input("Enter a number :"))
original = n
count =0
for i in range(1,n):
    if n%i==0:
        count+=i
if count==original:
    print("Perfect number ")
else:
    print("Not a perfect number ")

# Perfect number means sum of its factors (except that number ) == original number EX = 6,28,496

#range

n=int(input("Enter no :"))
for num in range(1,n):
    perfect =0
    for i in range(1,num):
        if num%i==0:
            perfect+=i
    if perfect==num:
        print(perfect,end=" ")
