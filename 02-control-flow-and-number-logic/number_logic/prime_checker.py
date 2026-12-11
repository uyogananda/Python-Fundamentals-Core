n = int(input("Enter a number :"))
if n<2:
    print("Not prime")
else:
    prime=True
for i in range(2,int(n**0.5)+1):
    if n%i==0:
        prime=False
        break;
print("prime" if prime else "not prime")

#Another
n = int(input("Enter number: "))

if n < 2:
    print("Not Prime")
else:
    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")