a = int(input("Enter a first number :"))
b = int(input("Enter a second number :"))

x,y=a,b
while y:
    x,y=y,x%y
gcd=x

lcm = (a*b)//gcd
print("LCM of a,b :",lcm)