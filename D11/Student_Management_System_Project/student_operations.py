
from file_operations import save_students


# Add student

# Add student
def add_student(students, form):

    try:
        student_id = int(form.get("student_id"))
        age = int(form.get("age"))
        mark = int(form.get("mark"))

    except (ValueError, TypeError):
        return "Please enter valid numbers."

    if age < 1 or mark < 0 or mark > 100:
        return "Check age and mark values."

    name = form.get("name", "").strip()
    course = form.get("course", "").strip()
    email = form.get("email", "").strip().lower()

    if not name or not course or not email:
        return "Please fill in all fields."

    for student in students:

        if student["student_id"] == student_id:
            return "Student ID already exists."

        if student["email"].strip().lower() == email:
            return "Email address already exists."

    new_student = {
        "student_id": student_id,
        "name": name,
        "age": age,
        "course": course,
        "email": email,
        "mark": mark
    }

    students.append(new_student)

    save_students(students)

    return None


# Find student by ID (used for update and delete)
def find_student(students, student_id):

    for student in students:

        if student["student_id"] == student_id:
            return student

    return None


# Search students by ID or Name
def search_students(students, search):

    search = str(search).strip().lower()

    results = []

    for student in students:

        if (search == str(student["student_id"]) or
                search in student["name"].lower()):

            results.append(student)

    return results


# Update student
def update_student(students, student_id, form):

    student = find_student(students, student_id)

    if student is None:
        return "Student not found."

    try:
        age = int(form.get("age"))
        mark = int(form.get("mark"))

    except (ValueError, TypeError):
        return "Please enter valid numbers."

    if age < 1 or mark < 0 or mark > 100:
        return "Check age and mark values."

    name = form.get("name", "").strip()
    course = form.get("course", "").strip()
    email = form.get("email", "").strip()

    if not name or not course or not email:
        return "Please fill in all fields."

    student["name"] = name
    student["age"] = age
    student["course"] = course
    student["email"] = email
    student["mark"] = mark

    save_students(students)

    return None


# Delete student
def delete_student(students, student_id):

    student = find_student(students, student_id)

    if student is not None:

        students.remove(student)

        save_students(students)

        return True

    return False
