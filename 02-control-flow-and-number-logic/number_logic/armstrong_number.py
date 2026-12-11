n = int(input("Enter a number :"))
digits = str(n)
power = len(digits)
armsno = sum(int(d) ** power for d in digits)
print("Armstrong no " if armsno==n else "Not a Armstrong no")

#Another
# ARmstrong Numbers means sum of each digit square of its number length qual to original number

n=int(input("Enter a number :"))
original = n
m=str(n)
o=len(m)
armstrong =0
while n!=0:
    digit = n%10 
    armstrong += (digit**o)
    n=n//10
if armstrong== original:
    print("It is a armstrong number")
else:
    print("Not armstrong")


#For in a range 

for i in range(1,1001):
    original = i
    m=str(i)
    o=len(m)
    armstrong =0
    while i!=0:
        digit = i%10 
        armstrong += (digit**o)
        i=i//10
    if armstrong== original:
        print(armstrong,end=" ")

