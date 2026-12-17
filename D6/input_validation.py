#Validate student age

try:
    age = int(input("Enter student age: "))

    if age <= 0:
        print("Age must be greater than zero")

    else:
        print("Valid age:", age)

except ValueError:
    print("Please enter a valid age")

#validate student mark

try:
    mark = float(input("Enter student mark: "))

    if mark < 0 or mark > 100:
        print("Mark must be between 0 and 100")

    else:
        print("Valid mark:", mark)

except ValueError:
    print("Please enter a numeric mark")




