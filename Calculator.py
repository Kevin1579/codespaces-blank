print("This is calculator Supports: Addition, Multiplication, Subtraction, Division")




while True:
        try:    
            Total = float(input("Type the first number: ").strip())
            break
        except ValueError:
            print("Invalid number. Please enter only digits")


while True:

    while True:
        operation = input("What is the Operation: +, -, /, * or = for ending the operations: ").strip()
        if operation not in [ "+", "-", "/", "*", "="]:
            print("Rewrite the operation in its sign +, -, /, *: ")
        else:
            break



    if operation == "=":
        print("final result is: ", Total)
        break
    
    
    while True:
        try:
            next_no = float(input("Type the second Number: ").strip())
            break
        except ValueError:
            print("Invalid number. Please enter only digits")


                
    if operation == "+":
        Total = Total + next_no
        
    elif operation == "*":
        Total = Total * next_no
        
    elif operation == "-":
        Total = Total - next_no
        
    elif operation == "/":
        while True:
            try:
                Total= Total/ next_no
                break
            except ZeroDivisionError:
                print("Can't divide by zero")
                while True:
                        try:
                            next_no = float(input("Type the second Number: ").strip())
                            break
                        except ValueError:
                            print("Invalid number. Please enter only digits")