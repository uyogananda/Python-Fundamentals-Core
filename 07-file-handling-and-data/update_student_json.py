import json

name = input("Enter student name to update: ")

with open("students.json", "r") as file:
    students = json.load(file)

found = False

for student in students:
    if student["name"].lower() == name.lower():

        new_city = input("Enter new city: ")

        student["city"] = new_city
        found = True
        print("Student updated successfully.")
        break

if found:
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)
else:
    print("Student not found.")