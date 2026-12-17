print("================================")
print("   STUDENT MANAGEMENT SYSTEM")
print("================================")

while True:

    print("\n1. Register Student")
    print("2. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        print("\n--- Student Registration ---")

        name = input("Enter student name: ")
        age = int(input("Enter student age: "))
        course = input("Enter student course: ")
        email = input("Enter student email: ")
        mark = float(input("Enter student mark: "))

        print("\n--- Registration Status ---")

        if age >= 18:
            print("Age Requirement: Eligible")
        else:
            print("Age Requirement: Not Eligible")

        if mark >= 40:
            print("Result: Passed")
        else:
            print("Result: Failed")

        print("\n--- Student Details ---")

        print("Name:", name)
        print("Age:", age)
        print("Course:", course)
        print("Email:", email)
        print("Mark:", mark)

    elif choice == "2":

        print("\nThank you for using Student Management System")
        break

    else:

        print("\nInvalid choice. Please try again.")
        continue