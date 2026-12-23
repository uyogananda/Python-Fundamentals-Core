import json

student = {
    "name": "John",
    "age": 20
}

json_data = json.dumps(student)

print(json_data)
print(type(json_data))

import json

json_data = '{"name": "John", "age": 20}'

student = json.loads(json_data)

print(student)
print(type(student))

import json

student = {
    "name": "John",
    "age": 20
}

with open("pythom.json", "w") as file:
    json.dump(student, file, indent=4)

import json

with open("pythom.json", "r") as file:
    student = json.load(file)

print(student)