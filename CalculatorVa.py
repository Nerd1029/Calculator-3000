def add(a, b):
    return a + b
def sub(a, b):
    return a - b
def mul(a, b):
    return a * b
def div(a, b):
    return a / b

print("Welcome to Calculator 3000!\nCopyright © 2025 by Louis J. Bara Jr. ALL RIGHTS RESERVED.")

while True:
    prompt = input("Enter an operation: ")
    prompt = prompt.lower()
    if prompt == "add":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print(add(num1, num2), "\n")

    elif prompt == "sub":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print(sub(num1, num2), "\n")

    elif prompt == "mul":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print(mul(num1, num2), "\n")

    elif prompt == "div":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print(div(num1, num2), "\n")

    elif prompt == "quit":
        exit("Bye! Thank you for using Calculator 3000!")