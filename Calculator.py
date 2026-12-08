
# Week 1 Internship Assignment
# Simple Calculator Program

print("===== SIMPLE CALCULATOR =====")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    result = num1 + num2
    print("Addition =", result)

elif operator == "-":
    result = num1 - num2
    print("Subtraction =", result)

elif operator == "*":
    result = num1 * num2
    print("Multiplication =", result)

elif operator == "/":
    if num2 == 0:
        print("Error: Cannot divide by zero!")
    else:
        result = num1 / num2
        print("Division =", result)

else:
    print("Invalid operator!")
