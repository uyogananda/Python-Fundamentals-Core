pwd = input("Enter Password : ")

specialch = "~!@#$%^&*():/.,"
found = False
for ch in pwd:
    if ch in specialch:
        found=True
        break

if found:
    print("Exist Special Characters in PassWord")
else:
    print("Special characters not included")