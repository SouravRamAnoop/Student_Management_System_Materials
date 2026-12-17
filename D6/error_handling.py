age = int(input("Enter your age: "))

print("Your age is:", age)


try:
    age = int(input("Enter your age: "))

    print("Your age is:", age)

except ValueError:
    print("Please enter a valid number")

#multiple errors

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Please enter numbers only")

#finally block

try:
    number = int(input("Enter a number: "))

    print("Number:", number)

except ValueError:
    print("Invalid input")

finally:
    print("Program execution completed")