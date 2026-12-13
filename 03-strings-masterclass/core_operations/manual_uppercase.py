n = input("Enter a string :")
result =" "
for i in n:
    if "a" <= i <= "z":
        result += chr(ord(i)-32)
    else:
        result += i

print(result) 

