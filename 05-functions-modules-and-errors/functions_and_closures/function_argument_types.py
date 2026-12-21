def student(name, age=18, *marks, **details):
    print("Name:", name)
    print("Age:", age)
    print("Marks:", marks)
    print("Details:", details)

student(
    "Yoga",
    22,
    85, 90, 95,
    city="Bangalore",
    course="AI & ML"
)
