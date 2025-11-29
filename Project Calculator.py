import math

def basic_calculator():
    print("\n--- Basic Calculator ---")
    num1 = float(input("Enter first number: "))
    op = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if op == "+":
        print("Result =", num1 + num2)
    elif op == "-":
        print("Result =", num1 - num2)
    elif op == "*":
        print("Result =", num1 * num2)
    elif op == "/":
        if num2 != 0:
            print("Result =", num1 / num2)
        else:
            print("Error: Cannot divide by zero!")
    else:
        print("Invalid Operator!")


def scientific_calculator():
    print("\n--- Scientific Calculator ---")
    print("1. Square Root")
    print("2. Power (x^y)")
    print("3. Sine")
    print("4. Cosine")
    print("5. Tangent")
    print("6. Log (Base 10)")

    choice = int(input("Choose operation (1-6): "))

    if choice == 1:
        n = float(input("Enter number: "))
        print("Result =", math.sqrt(n))

    elif choice == 2:
        x = float(input("Enter base: "))
        y = float(input("Enter exponent: "))
        print("Result =", math.pow(x, y))

    elif choice == 3:
        angle = float(input("Enter angle in degrees: "))
        print("Result =", math.sin(math.radians(angle)))

    elif choice == 4:
        angle = float(input("Enter angle in degrees: "))
        print("Result =", math.cos(math.radians(angle)))

    elif choice == 5:
        angle = float(input("Enter angle in degrees: "))
        print("Result =", math.tan(math.radians(angle)))

    elif choice == 6:
        n = float(input("Enter number: "))
        print("Result =", math.log10(n))

    else:
        print("Invalid Choice!")


while True:
    print("\n===== Python Calculator =====")
    print("1. Basic Calculator")
    print("2. Scientific Calculator")
    print("3. Exit")

    ch = int(input("Choose Option (1-3): "))

    if ch == 1:
        basic_calculator()
    elif ch == 2:
        scientific_calculator()
    elif ch == 3:
        print("Thank you for using the calculator!")
        break
    else:
        print("Invalid Input! Try again.")
