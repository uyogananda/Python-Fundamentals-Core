Note = input("Enter a note :-")

with open("notes.txt","a") as file:
    file.write( Note +"\n")
with open("notes.txt","r") as file:
    print("All notes:-")
    print(file.read())
