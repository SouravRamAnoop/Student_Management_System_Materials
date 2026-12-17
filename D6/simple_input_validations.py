#Program 1: Check whether a number is positive

number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
else:
    print("Zero or negative number")

#Program 2: Check whether the name is empty

name = input("Enter student name: ")

if name == "":
    print("Name cannot be empty")
else:
    print("Student Name:", name)

#A better approach is to use strip() to remove unnecessary spaces.

name = input("Enter student name: ")

if name.strip() == "":
    print("Name cannot be empty")
else:
    print("Student Name:", name)


#Program 3: Validate student marks
mark = float(input("Enter student mark: "))

if mark >= 0 and mark <= 100:
    print("Valid mark")
else:
    print("Invalid mark. Enter marks between 0 and 100.")

