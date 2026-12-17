students = [

    {"name": "Arun", "age": 21, "course": "Python"},
    {"name": "Rahul", "age": 22, "course": "Django"},
    {"name": "Anjali", "age": 20, "course": "React"}

]

print(students)

for student in students:

    print("\nStudent Name:", student["name"])
    print("Age:", student["age"])
    print("Course:", student["course"])