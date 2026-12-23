import json

university = {
    "university": "ABC University",

    "students": [
        {
            "name": "John",
            "course": "Computer Science"
        },
        {
            "name": "Alice",
            "course": "Mathematics"
        }
    ],

    "courses": [
        "Python",
        "Java",
        "Data Science"
    ],

    "teachers": [
        {
            "name": "Mr. Kumar",
            "subject": "Python"
        },
        {
            "name": "Ms. Priya",
            "subject": "Mathematics"
        }
    ]
}

with open("university.json", "w") as file:
    json.dump(university, file, indent=4)

print("Nested JSON created successfully.")

with open("university.json", "r") as file:
    w= json.load(file)
    print(w)