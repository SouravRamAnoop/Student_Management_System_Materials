
import json


# ==================================
# 1. LOAD STUDENTS FROM JSON FILE
# ==================================

def load_students():
    try:
        with open("students.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("JSON file is empty or invalid.")
        return []


# ==================================
# 2. SAVE STUDENTS INTO JSON FILE
# ==================================

def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# Load existing student records
students = load_students()


# ==================================
# 3. INPUT VALIDATION
# ==================================

def get_text(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty.")


def get_integer(message, minimum=None):
    while True:
        try:
            value = int(input(message))

            if minimum is not None and value < minimum:
                print("Value must be at least", minimum)
                continue

            return value

        except ValueError:
            print("Please enter a valid number.")


def get_mark():
    while True:
        mark = get_integer("Enter mark (0-100): ")

        if 0 <= mark <= 100:
            return mark

        print("Mark must be between 0 and 100.")


# ==================================
# 4. FIND STUDENT
# ==================================

def find_student(student_id):

    for student in students:

        if student["id"] == student_id:
            return student

    return None


# ==================================
# 5. ADD STUDENT
# ==================================

def add_student():

    print("\n--- Add Student ---")

    student_id = get_text("Enter student ID: ")

    if find_student(student_id):
        print("Student ID already exists.")
        return

    name = get_text("Enter name: ")

    age = get_integer("Enter age: ", 1)

    course = get_text("Enter course: ")

    email = get_text("Enter email: ")

    mark = get_mark()

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "email": email,
        "mark": mark
    }

    students.append(student)

    save_students()

    print("Student added successfully!")


# ==================================
# 6. VIEW ALL STUDENTS
# ==================================

def view_students():

    print("\n--- Student Records ---")

    if not students:
        print("No student records found.")
        return

    for student in students:

        print("------------------------")

        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Email:", student["email"])
        print("Mark:", student["mark"])


# ==================================
# 7. SEARCH STUDENT
# ==================================

def search_student():

    print("\n--- Search Student ---")

    student_id = get_text("Enter student ID: ")

    student = find_student(student_id)

    if student:

        print("\nStudent Found")

        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Email:", student["email"])
        print("Mark:", student["mark"])

    else:
        print("Student not found.")


# ==================================
# 8. UPDATE STUDENT
# ==================================

def update_student():

    print("\n--- Update Student ---")

    student_id = get_text("Enter student ID: ")

    student = find_student(student_id)

    if student:

        print("Enter new student details")

        student["name"] = get_text("Enter new name: ")

        student["age"] = get_integer("Enter new age: ", 1)

        student["course"] = get_text("Enter new course: ")

        student["email"] = get_text("Enter new email: ")

        student["mark"] = get_mark()

        save_students()

        print("Student updated successfully!")

    else:
        print("Student not found.")


# ==================================
# 9. DELETE STUDENT
# ==================================

def delete_student():

    print("\n--- Delete Student ---")

    student_id = get_text("Enter student ID: ")

    student = find_student(student_id)

    if student:

        students.remove(student)

        save_students()

        print("Student deleted successfully!")

    else:
        print("Student not found.")


# ==================================
# 10. MAIN MENU
# ==================================

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using the application!")
        break

    else:
        print("Invalid choice. Please try again.")
