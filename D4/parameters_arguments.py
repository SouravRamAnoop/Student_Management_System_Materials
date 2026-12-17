def welcome(name):
    print("Welcome", name)

welcome("Arun")
welcome("Rahul")
welcome("Anjali")


def student_details(name, age, course):
    print("Student Name:", name)
    print("Age:", age)
    print("Course:", course)

student_details("Arun", 21, "Python")
student_details("Rahul", 22, "Data Science")

def calculate_square(number):
    result = number * number
    print("Square:", result)

num = int(input("Enter a number: "))

calculate_square(num)


def student_details(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

student_details(course="Python",name="Arun",age=21
)


def welcome(name="Student"):
    print("Welcome", name)

welcome("Arun")
welcome()