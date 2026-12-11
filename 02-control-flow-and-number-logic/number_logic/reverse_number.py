n = int(input("Enter a number :"))
rev=0
temp = abs(n)
while temp >0:
    digit = temp%10
    rev = rev*10+digit
    temp //=10
if n<0:
    rev = -rev
print("Reversed number :",rev)

