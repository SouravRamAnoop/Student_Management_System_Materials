
#json.dump() – Save Python data into a JSON file

import json

students = [
    {"id": "101", "name": "John", "course": "Python"},
    {"id": "102", "name": "David", "course": "Django"}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)


#json.load() – Read JSON data from a file

import json

with open("students.json", "r") as file:
    students = json.load(file)

print(type(students))