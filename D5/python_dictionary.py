students = ["Arun", "Rahul", "Anjali", "Akhil"]

for student in students:
    print(student)

#Accessing 

student = {
    "name": "Arun",
    "age": 21,
    "course": "Python"
}

print(student["name"])
print(student["age"])
print(student["course"])

#new item

student = {
    "name": "Arun",
    "age": 21
}

student["course"] = "Python"

print(student)

#updating

student = {
    "name": "Arun",
    "age": 21,
    "course": "Python"
}

student["age"] = 22

print(student)

#removing

student = {
    "name": "Arun",
    "age": 21,
    "course": "Python"
}

student.pop("age")

print(student)


#loop

student = {
    "name": "Arun",
    "age": 21,
    "course": "Python"
}
print(student.items())
for key, value in student.items():
    print(key, ":", value)