# Function to display menu
def display_menu():

    print("\n================================")
    print("   STUDENT MANAGEMENT SYSTEM")
    print("================================")

    print("1. Register Student")
    print("2. Exit")

# Function to check age eligibility
def check_age(age):

    if age >= 18:
        return "Eligible"
    else:
        return "Not Eligible"

# Function to check student result
def check_result(mark):

    if mark >= 40:
        return "Passed"
    else:
        return "Failed"

# Function to register a student
def register_student():

    print("\n--- Student Registration ---")

    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter student course: ")
    email = input("Enter student email: ")
    mark = float(input("Enter student mark: "))

    # Calling other functions
    age_status = check_age(age)
    result = check_result(mark)

    print("\n--- Student Details ---")

    print("Name:", name)
    print("Age:", age)
    print("Course:", course)
    print("Email:", email)
    print("Mark:", mark)

    print("\n--- Registration Status ---")

    print("Age Requirement:", age_status)
    print("Result:", result)

# Main program
while True:

    display_menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":

        register_student()

    elif choice == "2":

        print("\nThank you for using Student Management System")
        break

    else:

        print("\nInvalid choice. Please try again.")