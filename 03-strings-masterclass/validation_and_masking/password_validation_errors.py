def pwdform(n):
    errors =[ ]
    if len(n)<8:errors.append("Min 9 char")
    if not any(c.isupper() for c in n):errors.append("Atleast one char is uppuer")
    if not any(c.islower() for c in n):errors.append("Atleast one char is lower")
    if not any(c.isdigit() for c in n):errors.append("Atleast one digit will available")
    return(not errors,errors)


password = input("Enter Password :")
ok , notokay =pwdform(password)
print("Valid"if ok else "not valid ",notokay)