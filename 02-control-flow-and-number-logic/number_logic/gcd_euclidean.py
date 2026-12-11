a = int(input("Enter a no :"))
b= int(input("Enter a no :"))

while b!=0:
    temp = b
    b=a%b
    a=temp

print(a)





n=int(input("Enter no :"))
for i in range(1,11):
    for j in range(1,11):
        print(i*j, end = "\t")
    print()


