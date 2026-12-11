n = int(input("Enter a number :"))

a=0
b=1

while n>0:
    if n==0:
        print(a)
        if n==1:
            print(b)
        else:
            a=a,a=b,a
            print(a)
        n+=1