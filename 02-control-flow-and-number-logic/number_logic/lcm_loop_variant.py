a=int(input("Enter a Number :"))
b=int(input("Enter a Number :"))
x=a
y=b

while y!=0:
    temp = y
    y=x%y
    x=temp

gcd=x

lcm = (a*b)/gcd
print("LCM :",lcm)