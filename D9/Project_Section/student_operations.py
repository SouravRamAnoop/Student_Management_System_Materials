
from file_operations import save_students

# ==================================
# INPUT VALIDATION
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
# FIND STUDENT
# ==================================

def find_student(students, student_id):

    for student in students:

        if student["id"] == student_id:
            return student

    return None

# ==================================
# ADD STUDENT FROM TERMINAL
# ==================================

def add_student(students):

    print("\n--- Add Student ---")

    student_id = get_text("Enter student ID: ")

    if find_student(students, student_id):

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

    save_students(students)

    print("Student added successfully!")

# ==================================
# ADD STUDENT FROM HTML FORM
# ==================================

def add_student_from_form(students, form_data):

    student_id = form_data.get("student_id", "").strip()

    name = form_data.get("name", "").strip()

    age = form_data.get("age", "").strip()

    course = form_data.get("course", "").strip()

    email = form_data.get("email", "").strip()

    mark = form_data.get("mark", "").strip()

    # Check empty fields
    if not all([student_id, name, age, course, email, mark]):

        return "All fields are required."

    # Check duplicate student ID
    if find_student(students, student_id):

        return "Student ID already exists."

    # Validate age
    try:

        age = int(age)

        if age < 1:
            return "Age must be greater than zero."

    except ValueError:

        return "Please enter a valid age."

    # Validate mark
    try:

        mark = int(mark)

        if mark < 0 or mark > 100:
            return "Mark must be between 0 and 100."

    except ValueError:

        return "Please enter a valid mark."

    # Create student dictionary
    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "email": email,
        "mark": mark
    }

    # Add student
    students.append(student)

    # Save into JSON file
    save_students(students)

    return None

# ==================================
# VIEW STUDENTS
# ==================================

def view_students(students):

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
# SEARCH STUDENT
# ==================================

def search_student(students):

    print("\n--- Search Student ---")

    student_id = get_text("Enter student ID: ")

    student = find_student(students, student_id)

    if student:

        print("Student Found")
        print("Name:", student["name"])

    else:

        print("Student not found.")

# ==================================
# UPDATE STUDENT
# ==================================

def update_student(students):

    print("\n--- Update Student ---")

    student_id = get_text("Enter student ID: ")

    student = find_student(students, student_id)

    if student:

        student["name"] = get_text("Enter new name: ")

        student["age"] = get_integer("Enter new age: ", 1)

        student["course"] = get_text("Enter new course: ")

        student["email"] = get_text("Enter new email: ")

        student["mark"] = get_mark()

        save_students(students)

        print("Student updated successfully!")

    else:

        print("Student not found.")

# ==================================
# DELETE STUDENT
# ==================================

def delete_student(students):

    print("\n--- Delete Student ---")

    student_id = get_text("Enter student ID: ")

    student = find_student(students, student_id)

    if student:

        students.remove(student)

        save_students(students)

        print("Student deleted successfully!")

    else:

        print("Student not found.")