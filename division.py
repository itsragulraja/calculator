def division(a, b):
    if b == 0:
        return "Cannot divide by zero"

    return a / b


if __name__ == "__main__":
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = division(a, b)

    print("Division result:", result)