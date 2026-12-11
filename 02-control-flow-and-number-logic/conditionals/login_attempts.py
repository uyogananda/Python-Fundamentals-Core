password = "Yoga123"
attempts =0

while attempts<3:
    n = input("Enter password :")
    if n==password:
        print("Grant Access")
        break
    else:
        print("Wronng Password ")
        attempts+=1
        if attempts<3:
            print("You Have remaining attempts are ", 3-attempts)
        else:
            print("You're account was locked until 24 Hours ")
