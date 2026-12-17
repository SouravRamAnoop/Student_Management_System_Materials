
# Store student records
students = []

# Function to get non-empty text
def get_text(message):

    while True:
        value = input(message).strip()

        if value == "":
            print("This field cannot be empty")
        else:
            return value

# Function to get a valid integer
def get_integer(message, minimum=None):

    while True:
        try:
            value = int(input(message))

            if minimum is not None and value < minimum:
                print("Value must be at least", minimum)
            else:
                return value

        except ValueError:
            print("Please enter a valid whole number")

# Function to get valid marks
def get_mark():

    while True:
        try:
            mark = float(input("Enter student mark: "))

            if mark < 0 or mark > 100:
                print("Mark must be between 0 and 100")
            else:
                return mark

        except ValueError:
            print("Please enter a valid mark")

# Function to check whether an ID exists
def find_student(student_id):

    for student in students:

        if student["id"] == student_id:
            return student

    return None

# Function to add a student
def add_student():

    print("\n--- Add Student ---")

    student_id = get_text("Enter student ID: ")

    if find_student(student_id) is not None:
        print("This student ID already exists")
        return

    name = get_text("Enter student name: ")
    age = get_integer("Enter student age: ", 1)
    course = get_text("Enter student course: ")
    email = get_text("Enter student email: ")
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

    print("\nStudent added successfully!")

# Function to view all students
def view_students():

    print("\n--- All Student Records ---")

    if len(students) == 0:
        print("No student records found")
        return

    for student in students:

        print("\n-------------------------")
        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Email:", student["email"])
        print("Mark:", student["mark"])
        print("-------------------------")

# Function to search for a student
def search_student():

    print("\n--- Search Student ---")

    student_id = get_text("Enter student ID: ")

    student = find_student(student_id)

    if student is None:
        print("Student not found")
    else:
        print("\nStudent ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Email:", student["email"])
        print("Mark:", student["mark"])

# Function to update a student
def update_student():

    print("\n--- Update Student ---")

    student_id = get_text("Enter student ID: ")

    student = find_student(student_id)

    if student is None:
        print("Student not found")
        return

    print("\nEnter updated student details")

    student["name"] = get_text("Enter new name: ")
    student["age"] = get_integer("Enter new age: ", 1)
    student["course"] = get_text("Enter new course: ")
    student["email"] = get_text("Enter new email: ")
    student["mark"] = get_mark()

    print("\nStudent details updated successfully!")

# Function to delete a student
def delete_student():

    print("\n--- Delete Student ---")

    student_id = get_text("Enter student ID: ")

    student = find_student(student_id)

    if student is None:
        print("Student not found")
        return

    students.remove(student)

    print("\nStudent deleted successfully!")

# Function to display menu
def display_menu():

    print("\n================================")
    print("   STUDENT MANAGEMENT SYSTEM")
    print("================================")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

# Main program
while True:

    display_menu()

    choice = input("\nEnter your choice: ")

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
        print("\nThank you for using Student Management System")
        break

    else:
        print("\nInvalid choice. Please try again.")