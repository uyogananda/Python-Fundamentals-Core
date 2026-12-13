s=input()
t=input()

if (len(s) and len(t)) and t in s+s:
    print("String is rotation ")

else:
    print("Not Rotation ")