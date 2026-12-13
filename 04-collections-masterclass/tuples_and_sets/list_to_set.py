num = list(map(int,input("enter 5 numbers by space :-").split()))

if len(num)!=5:
 print("enter exactly 5 numbers only")
else :
    unique_numbers=set(num)
    print("unique numbers are ", unique_numbers)