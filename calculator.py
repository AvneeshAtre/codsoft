a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

c = input(
    "Press + for Addition\n"
    "Press - for Subtraction\n"
    "Press * for Multiplication\n"
    "Press / for Division\n"
)

if c == "+":
    print("Result =", a + b)

elif c == "-":
    print("Result =", a - b)

elif c == "*":
    print("Result =", a * b)

elif c == "/":
    if b != 0:
        print("Result =", a / b)
    else:
        print("Division by zero is not possible")

else:
    print("Invalid Choice")