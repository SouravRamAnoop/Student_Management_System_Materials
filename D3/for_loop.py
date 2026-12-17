for number in range(1, 6):
    print(number)

number = int(input("Enter a number: "))

for i in range(1, 11):

    print(number, "x", i, "=", number * i)


total = 0

for i in range(1, 6):

    number = int(input("Enter a number: "))

    total = total + number

print("Total:", total)