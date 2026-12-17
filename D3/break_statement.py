number = 1

while number <= 10:

    print(number)

    if number == 5:
        break

    number += 1


while True:

    number = int(input("Enter a number (0 to stop): "))

    if number == 0:
        print("Program stopped")
        break

    print("You entered:", number)