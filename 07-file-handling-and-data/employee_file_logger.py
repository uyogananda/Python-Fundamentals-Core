import os
from datetime import datetime

EMPLOYEE_FILE = "employees.txt"
LOG_FILE = "logs.txt"


def log_activity(action):

    with open(LOG_FILE, "a") as log:

        current_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        log.write(f"{current_time} --> {action}\n")


def add_employee():

    emp_id = input("Employee ID : ")
    name = input("Name : ")
    salary = input("Salary : ")

    with open(EMPLOYEE_FILE, "a") as file:

        file.write(f"{emp_id},{name},{salary}\n")

    log_activity(f"Added Employee {emp_id}")


def view_employees():

    if not os.path.exists(EMPLOYEE_FILE):

        print("No Employee Records Found")
        return

    with open(EMPLOYEE_FILE, "r") as file:

        print("\n--- EMPLOYEES ---")

        for line in file:

            emp_id, name, salary = line.strip().split(",")

            print(
                f"ID: {emp_id} | "
                f"Name: {name} | "
                f"Salary: {salary}"
            )


def search_employee():

    search_id = input("Enter Employee ID : ")

    found = False

    with open(EMPLOYEE_FILE, "r") as file:

        for line in file:

            emp_id, name, salary = line.strip().split(",")

            if emp_id == search_id:

                print(
                    f"\nFound\n"
                    f"ID: {emp_id}\n"
                    f"Name: {name}\n"
                    f"Salary: {salary}"
                )

                found = True
                break

    if not found:
        print("Employee Not Found")


def update_salary():

    update_id = input("Employee ID : ")

    new_salary = input("New Salary : ")

    updated_lines = []

    found = False

    with open(EMPLOYEE_FILE, "r") as file:

        for line in file:

            emp_id, name, salary = line.strip().split(",")

            if emp_id == update_id:

                updated_lines.append(
                    f"{emp_id},{name},{new_salary}\n"
                )

                found = True

            else:

                updated_lines.append(line)

    with open(EMPLOYEE_FILE, "w") as file:

        file.writelines(updated_lines)

    if found:

        print("Salary Updated")

        log_activity(f"Updated Salary of {update_id}")

    else:

        print("Employee Not Found")


def delete_employee():

    delete_id = input("Employee ID : ")

    new_data = []

    found = False

    with open(EMPLOYEE_FILE, "r") as file:

        for line in file:

            emp_id, name, salary = line.strip().split(",")

            if emp_id != delete_id:

                new_data.append(line)

            else:

                found = True

    with open(EMPLOYEE_FILE, "w") as file:

        file.writelines(new_data)

    if found:

        print("Employee Deleted")

        log_activity(f"Deleted Employee {delete_id}")

    else:

        print("Employee Not Found")


def show_logs():

    if not os.path.exists(LOG_FILE):

        print("No Logs Available")
        return

    with open(LOG_FILE, "r") as file:

        print(file.read())


while True:

    print("\n===== EMPLOYEE MANAGER =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Update Salary")
    print("5. Delete Employee")
    print("6. Show Logs")
    print("7. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":
        add_employee()

    elif choice == "2":
        view_employees()

    elif choice == "3":
        search_employee()

    elif choice == "4":
        update_salary()

    elif choice == "5":
        delete_employee()

    elif choice == "6":
        show_logs()

    elif choice == "7":
        break

    else:
        print("Invalid Choice")