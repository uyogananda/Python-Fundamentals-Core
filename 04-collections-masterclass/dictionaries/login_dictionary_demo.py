Database = { "Yogananda" :"demo_pass_1",
           "Narendra" : "Nari1425",
           "Harikrishna" : "Hari9876",
           "Akash" : "Akash@!" }
username = input("Enter Username :")
pwd = input("ENter password :")
print(" Login succesfull " if Database.get(username)==pwd else "Invalid Credintials")