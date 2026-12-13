import re

def password_checker(password):
    if not 8<=len(password)<=25:
        return False
    if not password[0].isupper():
        return False
    if not re.search(r'[A-Z,a-z]',password):
        return False
    if not re.search(r'[~!@#$%^&*()|:?></.,]', password):
        return False
    if not re.search(r'\d',password):
        return False

    return True


passwords = [ "Yoga123",
            "Demo123@",
            "Yoga1239@",
            "Hari893273",
            "nari1425",
            "12345678",
            "Yoganandach"]

for password in passwords:
    print(password,password_checker(password))

def password_strength(password):

    length = len(password)

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        else:
            has_special = True

    score = 0

    if length >= 8:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_special:
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


print(password_strength("hello"))
print(password_strength("Hello123"))
print(password_strength("Hello@123"))