def check_result(mark):

    if mark >= 40:
        return "Passed"
    else:
        return "Failed"

student_mark = int(input("Enter student mark: "))

result = check_result(student_mark)

print("Student Result:", result)


def print_numbers(limit):

    for number in range(1, limit + 1):
        print(number)

print_numbers(5)