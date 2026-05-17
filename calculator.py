#Asks the user for an operation (addition, subtraction, multiplication, division) and two numbers.
#Execute the operation and display the result.
#It must be repeated until the user types "exit" as an operation.

while True:
    operation = input("Enter the operation (addition, subtraction, multiplication, division): ")
    if operation == "exit":
        break
    if operation not in ["addition", "subtraction", "multiplication", "division"]:
        print("Invalid operation")
        continue

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    if operation == "addition":
        result = num1 + num2
    elif operation == "subtraction":
        result = num1 - num2
    elif operation == "multiplication":
        result = num1 * num2
    elif operation == "division":
        if num2 == 0:
            print("Error: division by zero is not allowed.")
            continue
        result = num1 / num2
    print(f"The result is {result}")
    if result%3 == 0 and result%5 == 0:
        print("FizzBuzz")
    elif result%3 == 0:
        print("Fizz")
    elif result%5 == 0:
        print("Buzz")
    else:
        print(result)









