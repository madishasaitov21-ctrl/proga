#!/usr/bin/env python3
"""
Project 1: Simple Calculator
Learn: variables, input/output, conditionals, functions
"""

def calculator():
    """A simple calculator that performs basic arithmetic"""
    print("=" * 40)
    print("        SIMPLE CALCULATOR")
    print("=" * 40)
    
    try:
        # Get user input
        num1 = float(input("\nEnter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))
        
        # Perform calculation based on operator
        if operator == "+":
            result = num1 + num2
            print(f"\n{num1} + {num2} = {result}")
        
        elif operator == "-":
            result = num1 - num2
            print(f"\n{num1} - {num2} = {result}")
        
        elif operator == "*":
            result = num1 * num2
            print(f"\n{num1} × {num2} = {result}")
        
        elif operator == "/":
            if num2 == 0:
                print("\n❌ Error: Cannot divide by zero!")
                return
            result = num1 / num2
            print(f"\n{num1} ÷ {num2} = {result}")
        
        else:
            print("\n❌ Error: Invalid operator!")
            return
        
        print("=" * 40)
    
    except ValueError:
        print("\n❌ Error: Please enter valid numbers!")


def advanced_calculator():
    """Advanced calculator with multiple operations"""
    print("\n" + "=" * 40)
    print("      ADVANCED CALCULATOR")
    print("=" * 40)
    print("\nOperators available:")
    print("  + : Addition")
    print("  - : Subtraction")
    print("  * : Multiplication")
    print("  / : Division")
    print("  ** : Exponentiation")
    print("  % : Modulo (remainder)")
    print("  // : Floor division")
    
    try:
        num1 = float(input("\nEnter first number: "))
        operator = input("Enter operator: ")
        num2 = float(input("Enter second number: "))
        
        operations = {
            "+": num1 + num2,
            "-": num1 - num2,
            "*": num1 * num2,
            "/": num1 / num2 if num2 != 0 else "Error: Division by zero",
            "**": num1 ** num2,
            "%": num1 % num2 if num2 != 0 else "Error: Cannot modulo by zero",
            "//": num1 // num2 if num2 != 0 else "Error: Cannot divide by zero"
        }
        
        if operator in operations:
            result = operations[operator]
            print(f"\nResult: {result}")
        else:
            print("\n❌ Error: Invalid operator!")
    
    except ValueError:
        print("\n❌ Error: Please enter valid numbers!")


if __name__ == "__main__":
    # Run simple calculator
    calculator()
    
    # Ask if user wants to try advanced calculator
    choice = input("\nTry advanced calculator? (y/n): ").lower()
    if choice == "y":
        advanced_calculator()
    
    print("\nThank you for using the calculator!")
