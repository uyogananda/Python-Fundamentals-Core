import json
import os

FILENAME = "student_database.json"


def load_students():
    if not os.path.exists(FILENAME):
        return []

    with open(FILENAME, "r") as file:
        return json.load(file)


def save_students(students):
    with open(FILENAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student():
    students = load_students()

    name = input("Enter name: ")
    age = int(input("Enter age: "))
    city = input("Enter city: ")

    student = {
        "name": name,
        "age": age,
        "city": city
    }

    students.append(student)

    save_students(students)

    print("Student added successfully.")


def view_students():
    students = load_students()

    if not students:
        print("No students found.")
        return

    for student in students:
        print(student)


def search_student():
    name = input("Enter student name: ")

    students = load_students()

    for student in students:
        if student["name"].lower() == name.lower():
            print("Student found:")
            print(student)
            return

    print("Student not found.")


def update_student():
    name = input("Enter student name to update: ")

    students = load_students()

    for student in students:
        if student["name"].lower() == name.lower():

            student["age"] = int(
                input("Enter new age: ")
            )

            student["city"] = input(
                "Enter new city: "
            )

            save_students(students)

            print("Student updated successfully.")
            return

    print("Student not found.")


def delete_student():
    name = input("Enter student name to delete: ")

    students = load_students()

    new_students = [
        student
        for student in students
        if student["name"].lower() != name.lower()
    ]

    if len(new_students) == len(students):
        print("Student not found.")
    else:
        save_students(new_students)
        print("Student deleted successfully.")


while True:

    print("\n--- STUDENT DATABASE ---")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Program exited.")
        break

    else:
        print("Invalid choice.")