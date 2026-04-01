# Simple Calculator for CODSOFT Task 2
# Designed by [Your Name]

def calculator():
    print("Select Operation:")
    print("+ : Add")
    print("- : Subtract")
    print("* : Multiply")
    print("/ : Divide")
    print("% : Modulus")
    print("** : Power")

    # Take user input
    operator = input("Enter operator (+, -, *, /, %, **): ")
    
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid number input. Please enter numerical values.")
        return

    # Perform calculation based on operator
    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 != 0:
            result = num1 / num2
        else:
            result = "Error! Division by zero."
    elif operator == '%':
        result = num1 % num2
    elif operator == '**':
        result = num1 ** num2
    else:
        result = "Invalid Operator"

    print(f"Result: {result}")

# Run the calculator
if __name__ == "__main__":
    calculator()
