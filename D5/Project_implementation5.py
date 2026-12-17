# Store multiple student records
students = []

# Function to display menu
def display_menu():

    print("\n================================")
    print("   STUDENT MANAGEMENT SYSTEM")
    print("================================")

    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

# Function to add a student
def add_student():

    print("\n--- Add Student ---")

    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter student course: ")
    email = input("Enter student email: ")
    mark = float(input("Enter student mark: "))

    # Create a dictionary for one student
    student = {
        "name": name,
        "age": age,
        "course": course,
        "email": email,
        "mark": mark
    }

    # Add dictionary to the students list
    students.append(student)

    print("\nStudent added successfully!")

# Function to view all students
def view_students():

    print("\n--- Student Records ---")

    if len(students) == 0:

        print("No student records found.")

    else:

        for student in students:

            print("\n-------------------------")
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            print("Email:", student["email"])
            print("Mark:", student["mark"])
            print("-------------------------")

# Main program
while True:

    display_menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":

        add_student()

    elif choice == "2":

        view_students()

    elif choice == "3":

        print("\nThank you for using Student Management System")
        break

    else:

        print("\nInvalid choice. Please try again.")