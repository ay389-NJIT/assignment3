""" 
app/calculator.py - Simple calculator for add, subtract, multiply, and divide operations.
"""

# Import math operations from operations.py
from app.operations import Operations

def calculator():
    """Basic REPL calculator that performs addition, subtraction, multiplication, and division."""
    
    # Welcome message
    print("Welcome to the calculator REPL! Type 'exit' to quit")
    
    # Main loop - continues until user exits
    while True:
        # Get user input
        user_input = input("Enter an operation (add, subtract, multiply, divide) and two numbers, or 'exit' to quit: ")

        # Check for exit command
        if user_input.lower() == "exit":
            print("Exiting calculator...")
            break

        try:
            # Parse operation and numbers from input
            operation, num1, num2 = user_input.split()
            # Convert strings to floats
            num1, num2 = float(num1), float(num2)
        except ValueError:
            # Handle invalid input format
            print("Invalid input. Please follow the format: <operation> <num1> <num2>")
            continue

        # Execute the requested operation
        if operation == "add":
            result = Operations.addition(num1, num2)
        elif operation == "subtract":
            result = Operations.subtraction(num1, num2)
        elif operation == "multiply":
            result = Operations.multiplication(num1, num2)
        elif operation == "divide":
            try:
                result = Operations.division(num1, num2)
            except ValueError as e:
                # Handle division by zero
                print(e)
                continue
        else:
            # Handle unknown operations
            print(f"Unknown operation '{operation}'. Supported operations: add, subtract, multiply, divide.")
            continue

        # Display result
        print(f"Result: {result}")


# __init__.py makes a folder a Python package, enabling imports like "from app.calculator import calculator".
# It can be empty or contain code, but its primary purpose is to mark the directory as a package.