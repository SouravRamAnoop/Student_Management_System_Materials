
# Import file handling functions
from file_operations import load_students

# Import student operation functions
from student_operations import (
    add_student,
    view_students,
    search_student,
    update_student,
    delete_student
)

# Load existing student records
students = load_students()

# ==================================
# MAIN MENU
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

        add_student(students)

    elif choice == "2":

        view_students(students)

    elif choice == "3":

        search_student(students)

    elif choice == "4":

        update_student(students)

    elif choice == "5":

        delete_student(students)

    elif choice == "6":

        print("Thank you for using the application!")

        break

    else:

        print("Invalid choice. Please try again.")