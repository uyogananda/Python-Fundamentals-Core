def email_validator(email):
    if email.count("@")!=1:
        return False
    username , domain = email.split("@")

    if not username or not domain:
        return False
    if "." not in domain:
        return False
    if domain.startswith(".") or domain.endswith("."):
        return False

    return True

emails =["Yoga@gmail.com",
        ".yoga@gmail.com",
        "yoga.com",
        "yogagmail@.com"
        ]

for email in emails:
    print(email,email_validator(email))


