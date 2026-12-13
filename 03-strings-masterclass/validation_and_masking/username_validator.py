def username_validate(username):
    if not 5<= len(username) <=15:
        return False

    if username[0].isdigit():
        return False

    for ch in username:
        if  ch.isalnum() or ch.isalpha()  or username=="-":
            return  True

    return True

usernames = ["yoga",
             "yogananda._",
             "yogananda",
             "12yoga"]

for username in usernames:
    print(username,username_validate(username))