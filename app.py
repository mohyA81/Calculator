# Simple calculator with four basic operations:

a = float(input("Number1: "))
b = float(input("Number2: "))
op = input("Operator(+, -, *, /, %): ")

if op == "+":
    print("equal:", a + b)
elif op == "-":
    print("equal:", a - b)
elif op == "*":
    print("equal:", a * b)
elif op == "/":
    if b != 0:
        print("equal:", a / b)
    else:
        print("Division by zero is not possible.")
else:
    print("Invalid Operator")
