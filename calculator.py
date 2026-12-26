from addition import addition
from subtraction import subtraction
from multiplication import multiplication
from division import division

while True:
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "5":
        print("Thank you!")
        break

    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice")
        continue

    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == "1":
            print("Result:", addition(a, b))

        elif choice == "2":
            print("Result:", subtraction(a, b))

        elif choice == "3":
            print("Result:", multiplication(a, b))

        elif choice == "4":
            print("Result:", division(a, b))

    except ValueError:
        print("Please enter valid numbers.")