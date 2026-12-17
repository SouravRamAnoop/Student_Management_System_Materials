#file writing

file = open("students.txt", "w")

file.write("John - Python\n")
file.write("David - Django\n")

file.close()

#file reading

file = open("students.txt", "r")

content = file.read()

print(content)

file.close()

#using with statement

with open("students.txt", "w") as file:
    file.write("John - Python")