print("This is calculator Supports: Addition, Multiplication, Subtraction, Division")

while True:
    try:    
        no_1 = float(input("Type the first number: "))
        break
    except ValueError:
        print("Invalid number. Please enter only digits")
while True:
    try:
        no_2 = float(input("Type the second Number: "))
        break
    except ValueError:
        print("Invalid number. Please enter only digits")
while True:
    operation = input("What is the Operation: +, -, /, *: ")

    if operation == "+":
        print(no_1 + no_2)
        break
    elif operation == "*":
        print(no_1 * no_2)
        break
    elif operation == "-":
        print(no_1 - no_2)
        break
    elif operation == "/":
        print(no_1 / no_2)
        break
    else:
        print("Rewrite the operation in its sign +, -, /, *: ")